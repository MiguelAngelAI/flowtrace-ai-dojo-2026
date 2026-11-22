"""Offline checks for provider alignment parsing; no provider or audio calls."""
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location('import_elevenlabs', Path(__file__).with_name('import-elevenlabs.py'))
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def aligned(text):
    return {'characters': list(text), 'character_start_times_seconds': [i / 10 for i in range(len(text))], 'character_end_times_seconds': [(i + 1) / 10 for i in range(len(text))]}


class AlignmentTests(unittest.TestCase):
    def test_words_preserve_punctuation_and_actual_end(self):
        words = module.words_from_alignment('Hello, world.', aligned('Hello, world.'))
        self.assertEqual(words, [{'Text': 'Hello,', 'StartMs': 0, 'EndMs': 600}, {'Text': 'world.', 'StartMs': 700, 'EndMs': 1300}])

    def test_whitespace_and_unicode(self):
        result = module.words_from_alignment('Clear evidence.', aligned('  Clear\n evidence.  '))
        self.assertEqual([w['Text'] for w in result], ['Clear', 'evidence.'])

    def test_changed_script_rejected(self):
        with self.assertRaises(ValueError):
            module.words_from_alignment('Currency is missing.', aligned('Currency is present.'))

    def test_missing_or_inconsistent_alignment_rejected(self):
        for value in [{}, {'characters': ['a'], 'character_start_times_seconds': [0], 'character_end_times_seconds': []}]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                module.words_from_alignment('a', value)

    def test_invalid_times_rejected(self):
        for invalid in [-1, float('nan'), float('inf'), True, '0']:
            value = aligned('a')
            value['character_start_times_seconds'][0] = invalid
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                module.words_from_alignment('a', value)

    def test_overlapping_words_rejected(self):
        value = aligned('a b')
        value['character_end_times_seconds'][0] = 0.9
        with self.assertRaises(ValueError):
            module.words_from_alignment('a b', value)

    def test_zero_duration_word_rejected(self):
        value = aligned('a')
        value['character_end_times_seconds'][0] = 0
        with self.assertRaises(ValueError):
            module.words_from_alignment('a', value)


def transcript(words):
    return {'text': ' '.join(words), 'words': [{'text': w, 'type': 'word', 'start': float(i), 'end': i + 0.8} for i, w in enumerate(words)]}


class TranscriptTests(unittest.TestCase):
    def test_preserves_script_case_and_punctuation(self):
        words, mapping = module.words_from_transcript('Currency is missing.', transcript(['currency', 'is', 'missing']))
        self.assertEqual([w['Text'] for w in words], ['Currency', 'is', 'missing.'])
        self.assertEqual(mapping[-1]['transcript_indexes'], [2])

    def test_merges_actual_acronym_and_name_intervals(self):
        words, mapping = module.words_from_transcript('FlowTrace AI uses MCP.', transcript(['flow', 'trace', 'AI', 'uses', 'M', 'C', 'P']))
        self.assertEqual(words[0], {'Text': 'FlowTrace', 'StartMs': 0, 'EndMs': 1800})
        self.assertEqual(words[-1], {'Text': 'MCP.', 'StartMs': 4000, 'EndMs': 6800})
        self.assertEqual(mapping[-1]['transcript_indexes'], [4, 5, 6])

    def test_shared_token_keeps_phrase_without_invented_subword_times(self):
        words, _ = module.words_from_transcript('FlowTrace AI', transcript(['FlowTraceAI']))
        self.assertEqual(words, [{'Text': 'FlowTrace AI', 'StartMs': 0, 'EndMs': 800}])

    def test_different_or_missing_content_rejected(self):
        for observed in [['Currency', 'is', 'present'], ['Currency', 'missing']]:
            with self.subTest(observed=observed), self.assertRaises(ValueError):
                module.words_from_transcript('Currency is missing.', transcript(observed))

    def test_transcript_text_must_agree(self):
        value = transcript(['currency'])
        value['text'] = 'different'
        with self.assertRaises(ValueError):
            module.words_from_transcript('currency', value)

    def test_overlapping_invalid_and_event_tokens_rejected(self):
        for change in [{'start': float('nan')}, {'end': 0}, {'type': 'audio_event'}]:
            value = transcript(['currency'])
            value['words'][0].update(change)
            with self.subTest(change=change), self.assertRaises(ValueError):
                module.words_from_transcript('currency', value)
        value = transcript(['currency', 'missing'])
        value['words'][1]['start'] = 0.1
        with self.assertRaises(ValueError):
            module.words_from_transcript('currency missing', value)


class AudioBoundaryTests(unittest.TestCase):
    def test_real_scene_01_rounding_is_recorded(self):
        words = [{'Text': 'workspace.', 'StartMs': 10900, 'EndMs': 11378}]
        adjustments = module.bound_word_ends(words, 11377.7777778)
        self.assertEqual(words[0]['EndMs'], 11377.778)
        self.assertEqual(adjustments[0]['provider_end_ms'], 11378)
        self.assertEqual(adjustments[0]['difference_ms'], 0.222)

    def test_larger_offset_is_not_silently_trimmed(self):
        with self.assertRaises(ValueError):
            module.bound_word_ends([{'Text': 'word', 'StartMs': 0, 'EndMs': 1001}], 1000)

    def test_zero_length_clamp_rejected(self):
        with self.assertRaises(ValueError):
            module.bound_word_ends([{'Text': 'word', 'StartMs': 1000, 'EndMs': 1000.4}], 1000)


if __name__ == '__main__':
    unittest.main()
