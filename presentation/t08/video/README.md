# FlowTrace T08 video source

Isolated Remotion project; it does not modify application dependencies or logic.
The film uses real captured screenshots from release `ed232255f09da83f684c8803f4bb862816e4443a` and local synthetic English narration. It is an edited recorded presentation, not live footage. Source-controlled files include scene copy/timing, editable JSX scenes, subtitles, preparation scripts, pins and asset hashes. `public/`, audio, captures, node_modules and rendered media are ignored.

## Rebuild on Windows

From this directory after installing Node 22 and the project's Python 3.12 runtime:

```powershell
npm.cmd ci
../../../.venv/Scripts/python.exe scripts/prepare-media.py
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/narrate.ps1
../../../.venv/Scripts/python.exe scripts/build-timeline.py
npm.cmd run lint
npm.cmd run dev -- --port=3100
npm.cmd run render
```

`prepare-media.py` expects the accepted T08 rehearsal captures at `artifacts/t08/captures/final/run-1/` and rejects a failed/different-revision capture. First reproduce the root T08 capture procedure if these ignored artifacts are absent. These generated recordings are local deliverables, not recoverable from source alone. `narrate.ps1` requires installed Microsoft Zira Desktop and uses System.Speech offline, producing 16 kHz PCM WAV and word callbacks. Regenerate the timeline after editing narration; it rejects truncated audio or invalid caption intervals. For a different recording, replace the media and regenerate/review its source/hash manifest.

The final artifact is `artifacts/t08/video/flowtrace-demo.mp4`, H.264/AAC, 1920x1080, 30 fps, 164 seconds. Subtitle sidecar: `subtitles.srt`. Complete narration/storyboard: `docs/t08/VIDEO_PLAN.md`. No external stock footage, music or customer data is used. Screenshot cropping changes framing only. Case IDs are synthetic.

Studio's registered composition is `FlowTraceDemo`. Each scene, narration and subtitle block is an authored JSX node; headline/capture props use Interactive schemas. Caption arrays are generated but remain inline/source-editable; editing `scenes.json` then rerunning scripts is the durable workflow. The `Shot` component controls shared typography and framing. `src/recorded-evidence.ts` contains a small generated excerpt of actual run verification, not application behavior.

Remotion 4.0.545 packages / React 19.3.1 are pinned separately. The unused scaffold ESLint toolchain initially introduced 9 moderate advisory findings and was removed; the final audit reported 0. TypeScript remains the source checker. No force update was used. Confirm applicable Remotion terms before future distribution: https://www.remotion.dev/license. This does not select a public project license.

Basic caption component follows the official source at https://www.remotion.dev/elements/captions/basic-captions.md (formatting condensed only). Studio/render workflow: https://www.remotion.dev/docs/cli/render. The scaffold was created inside the existing worktree without a nested Git repository.
