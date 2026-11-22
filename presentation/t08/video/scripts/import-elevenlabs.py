"""Build a new local video candidate from authorized ElevenLabs timing responses.

This script is offline: it neither reads credentials nor calls the provider.
Input: 01.json through 10.json from the official /with-timestamps endpoint,
using mp3_44100_128 output. Never put provider responses or audio in Git.
Alternatively --timing-format transcript accepts 01.mp3 and 01.transcript.json
through 10, with genuine Scribe word timestamps. It does not estimate timings.
"""

import argparse
import base64
import hashlib
import json
import math
import re
import shutil
import subprocess
import sys
import wave
from pathlib import Path


def words_from_alignment(text: str, alignment: dict) -> list[dict]:
    characters = alignment.get('characters', [])
    starts = alignment.get('character_start_times_seconds', [])
    ends = alignment.get('character_end_times_seconds', [])
    if not characters or not (len(characters) == len(starts) == len(ends)):
        raise ValueError('Missing or inconsistent character alignment')
    if any(not isinstance(char, str) or len(char) != 1 for char in characters):
        raise ValueError('Expected one Unicode character per alignment item')
    actual = ''.join(characters)
    if actual.split() != text.split():
        raise ValueError('Alignment does not match the reviewed scene text')
    for index, (start, end) in enumerate(zip(starts, ends)):
        if any(isinstance(t, bool) or not isinstance(t, (int, float)) or not math.isfinite(t) for t in (start, end)):
            raise ValueError('Alignment contains a non-finite or nonnumeric time')
        if not 0 <= start <= end or (index and start < starts[index - 1]):
            raise ValueError('Alignment times must be nonnegative and ordered')
    words = []
    for match in re.finditer(r'\S+', actual):
        start = round(starts[match.start()] * 1000, 3)
        end = round(max(ends[match.start():match.end()]) * 1000, 3)
        if start >= end or (words and start < words[-1]['EndMs']):
            raise ValueError('Word intervals must have duration and cannot overlap')
        words.append({'Text': match.group(), 'StartMs': start, 'EndMs': end})
    return words


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def words_from_transcript(text: str, transcript: dict) -> tuple[list[dict], list[dict]]:
    """Map actual ASR intervals to exact script words without interpolating time."""
    def key(value: str) -> str:
        return re.sub(r'[\W_]+', '', value).casefold()

    source_words = []
    for index, item in enumerate(transcript.get('words', [])):
        if item.get('type') == 'spacing':
            continue
        if item.get('type') != 'word' or not isinstance(item.get('text'), str):
            raise ValueError('Expected only speech words and spacing in the transcript')
        start, end = item.get('start'), item.get('end')
        if any(isinstance(t, bool) or not isinstance(t, (int, float)) or not math.isfinite(t) for t in (start, end)):
            raise ValueError('Transcript contains an invalid timestamp')
        if not 0 <= start < end or (source_words and start < source_words[-1]['end']):
            raise ValueError('Transcript word intervals must be positive and ordered')
        if key(item['text']):
            source_words.append(dict(item, original_index=index))
    expected = re.findall(r'\S+', text)
    if not source_words or key(''.join(w['text'] for w in source_words)) != key(text):
        raise ValueError('Transcript differs from the reviewed narration; review the audio')
    if not isinstance(transcript.get('text'), str) or key(transcript['text']) != key(text):
        raise ValueError('Transcript text and reviewed narration differ')
    words, mappings = [], []
    expected_index = source_index = 0
    while expected_index < len(expected):
        first_expected, first_source = expected_index, source_index
        expected_key, source_key = key(expected[expected_index]), key(source_words[source_index]['text'])
        while expected_key != source_key:
            if source_key.startswith(expected_key) and expected_index + 1 < len(expected):
                expected_index += 1
                expected_key += key(expected[expected_index])
            elif expected_key.startswith(source_key) and source_index + 1 < len(source_words):
                source_index += 1
                source_key += key(source_words[source_index]['text'])
            else:
                raise ValueError('Cannot map transcript words without changing the script')
        start = round(source_words[first_source]['start'] * 1000, 3)
        end = round(source_words[source_index]['end'] * 1000, 3)
        display = ' '.join(expected[first_expected:expected_index + 1])
        words.append({'Text': display, 'StartMs': start, 'EndMs': end})
        mappings.append({'script_text': display, 'script_word_indexes': list(range(first_expected, expected_index + 1)), 'transcript_indexes': [w['original_index'] for w in source_words[first_source:source_index + 1]], 'transcript_text': [w['text'] for w in source_words[first_source:source_index + 1]], 'start_ms': start, 'end_ms': end, 'timing_method': 'actual ASR interval boundaries; no interpolation'})
        expected_index += 1
        source_index += 1
    if source_index != len(source_words):
        raise ValueError('Transcript contains unmatched words')
    return words, mappings


def run_checked(command: list[str]) -> None:
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=60)
    except subprocess.TimeoutExpired as error:
        raise ValueError('Local media command exceeded the 60-second limit') from error
    if result.returncode:
        # Do not relay arbitrary provider data or local paths from a decoder error.
        raise ValueError(f'Local media command failed with exit code {result.returncode}')


def decode_mp3(ffmpeg: Path, source: Path, destination: Path) -> None:
    # Force a non-playlist input format; permit no HTTP or other network protocol.
    run_checked([str(ffmpeg), '-nostdin', '-v', 'error', '-n', '-protocol_whitelist', 'file,pipe', '-f', 'mp3', '-i', str(source), '-acodec', 'pcm_s16le', '-ar', '44100', '-ac', '1', str(destination)])


def bound_word_ends(words: list[dict], audio_ms: float) -> list[dict]:
    """Account only for half-millisecond ASR rounding at the decoded boundary."""
    adjustments = []
    limit = round(audio_ms, 3)
    for index, word in enumerate(words):
        if word['EndMs'] > limit:
            difference = word['EndMs'] - limit
            if difference > 0.500001 or word['StartMs'] >= limit:
                raise ValueError('Word timing exceeds decoded audio beyond rounding precision')
            adjustments.append({'caption_unit_index': index, 'provider_end_ms': word['EndMs'], 'bounded_end_ms': limit, 'difference_ms': round(difference, 3), 'reason': 'Provider millisecond rounding at the gapless PCM boundary'})
            word['EndMs'] = limit
    return adjustments


def create_candidate(responses: Path, output: Path, timing_format: str = 'character') -> dict:
    source = Path(__file__).resolve().parents[1]
    root = source.parents[2]
    allowed = (root / 'artifacts/t092/media').resolve()
    output = output.resolve()
    if not output.is_relative_to(allowed) or output == allowed:
        raise ValueError('Output must be a new directory under artifacts/t092/media')
    if output.exists():
        raise ValueError('Output already exists; preserve it and choose a new directory')
    narration = json.loads((source / 'narration-en.json').read_text(encoding='utf-8'))
    shots = json.loads((source / 'scenes.json').read_text(encoding='utf-8'))
    if [s['id'] for s in shots] != [s['id'] for s in narration['scenes']]:
        raise ValueError('Reviewed narration and storyboard scene IDs differ')
    inputs = []
    for scene in narration['scenes']:
        if not re.fullmatch(r'\d{2}', scene['id']):
            raise ValueError('Invalid scene ID')
        if timing_format == 'character':
            path = responses / f'{scene["id"]}.json'
            response = json.loads(path.read_text(encoding='utf-8'))
            words = words_from_alignment(scene['text'], response.get('alignment') or {})
            audio = base64.b64decode(response['audio_base64'], validate=True)
            mapping = None
        else:
            path = responses / f'{scene["id"]}.transcript.json'
            response = json.loads(path.read_text(encoding='utf-8'))
            words, mapping = words_from_transcript(scene['text'], response)
            audio = (responses / f'{scene["id"]}.mp3').read_bytes()
        if not audio or len(audio) > 10_000_000:
            raise ValueError('Scene audio is empty or exceeds the local production bound')
        inputs.append((scene, words, audio, sha(path), mapping))
    captures = json.loads((source / 'asset-manifest.json').read_text(encoding='utf-8'))
    for name, expected in captures['images'].items():
        if sha(source / 'public/captures' / name) != expected:
            raise ValueError('An original product capture changed')
    output.mkdir(parents=True)
    for name in ['package.json', 'package-lock.json', 'tsconfig.json', '.gitignore', '.prettierrc', 'remotion.config.ts', 'REMOTION_LICENSE.md', 'narration-en.json', 'asset-manifest.json']:
        shutil.copy2(source / name, output / name)
    for name in ['src', 'scripts']:
        shutil.copytree(source / name, output / name, ignore=shutil.ignore_patterns('__pycache__'))
    shutil.copytree(source / 'public/captures', output / 'public/captures')
    audio_folder = output / 'public/audio-elevenlabs'
    audio_folder.mkdir()
    ffmpeg = source / 'node_modules/@remotion/compositor-win32-x64-msvc/ffmpeg.exe'
    if not ffmpeg.is_file():
        raise ValueError('Install the pinned local Remotion dependencies before importing')
    start = 0
    audio_records = []
    for shot, (scene, words, audio, response_hash, mapping) in zip(shots, inputs):
        mp3 = audio_folder / f'{scene["id"]}.mp3'
        wav = audio_folder / f'{scene["id"]}.wav'
        mp3.write_bytes(audio)
        decode_mp3(ffmpeg, mp3, wav)
        with wave.open(str(wav)) as decoded:
            audio_ms = decoded.getnframes() / decoded.getframerate() * 1000
            samples = decoded.readframes(decoded.getnframes())
        if audio_ms <= 0:
            raise ValueError(f'Scene {scene["id"]} contains no decoded audio')
        boundary_adjustments = bound_word_ends(words, audio_ms)
        if not any(samples):
            raise ValueError(f'Scene {scene["id"]} contains no audible sample data')
        (audio_folder / f'{scene["id"]}.words.json').write_text(json.dumps(words, indent=2) + '\n', encoding='utf-8')
        # Half a second after actual speech, rounded up to an integer frame boundary.
        duration = math.ceil(audio_ms / 1000 + 0.5)
        shot.update(start=start, duration=duration, voice=scene['text'], audio_directory='audio-elevenlabs')
        audio_records.append({'scene': scene['id'], 'response_sha256': response_hash, 'mp3_sha256': sha(mp3), 'wav_sha256': sha(wav), 'words_sha256': sha(audio_folder / f'{scene["id"]}.words.json'), 'audio_ms': round(audio_ms, 3), 'scene_start_seconds': start, 'scene_duration_seconds': duration, 'caption_units': len(words), 'timing_source': 'TTS character alignment' if timing_format == 'character' else 'actual ASR word timestamps', 'transcript_mapping': mapping, 'boundary_adjustments': boundary_adjustments})
        start += duration
    (output / 'scenes.json').write_text(json.dumps(shots, indent=2) + '\n', encoding='utf-8')
    run_checked([sys.executable, str(output / 'scripts/build-timeline.py')])
    report = {'status': 'candidate_imported_not_rendered', 'provider': 'ElevenLabs', 'timing_format': timing_format, 'official_api': 'https://elevenlabs.io/docs/api-reference/text-to-speech/convert-with-timestamps' if timing_format == 'character' else 'https://elevenlabs.io/docs/api-reference/speech-to-text/convert', 'generation_performed_by_this_script': False, 'rights_verified_by_this_script': False, 'source_application_revision': captures['revision'], 'scene_count': len(shots), 'duration_seconds': start, 'within_requested_120_to_180_seconds': 120 <= start <= 180, 'audio': audio_records, 'original_source_unchanged': True, 'next_step': 'Verify provider/voice/license record, inspect the new timing, lint and render this candidate, then verify full audio/video and exact subtitles before promotion.'}
    (output / 'narration-import.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--responses', type=Path, required=True)
    parser.add_argument('--output-project', type=Path, required=True)
    parser.add_argument('--timing-format', choices=['character', 'transcript'], default='character')
    args = parser.parse_args()
    print(json.dumps(create_candidate(args.responses.resolve(), args.output_project, args.timing_format), indent=2))
