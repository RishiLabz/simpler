# Local rough cut

The bundled [cut.py](../scripts/cut.py) makes an H.264 MP4 review copy with the source framing and optional AAC audio. Use Python 3.10+ and FFmpeg with ffprobe, libx264 and AAC on PATH. No Python packages are required. Use a local destination that supports hard links. Keep working files in the user's project, outside the installed skill.

## Check fit

Inspect trusted local media first.

```sh
ffprobe -v error -show_streams -show_format -of json "take.mp4"
```

Use the helper for **one** SDR, even-dimension, constant-frame-rate MP4 or MOV file with one video stream and optionally one matching audio stream, both starting at zero. Check rotation, frame rate, stream durations, color transfer and audio layout. Matching reported frame rates alone cannot establish constant frame timing. Use the host editor for variable cadence, HDR, delayed audio, multiple sources, captions, reframing, transitions or final mastering. Keep the original timebase and color information in the project.

## Assemble

Save 1–64 ordered pairs of source seconds in a new UTF-8 JSON file, for example `selects-v1.json`. The first number is inclusive and the second exclusive. Both round to the nearest source frame. Reordering and repetition are intentional. Keep a separate human-readable note mapping each selection to a story beat.

```json
[[8.5, 11.0], [1.0, 4.5], [12.0, 15.0]]
```

This example needs at least 15 seconds of footage. It puts the reveal first and runs for about nine seconds. Substitute real selects. Resolve the script relative to the folder containing SKILL.md. From a repository checkout run

```sh
python skills/apex/scripts/cut.py "take.mp4" "selects-v1.json" "review-v1.mp4"
ffmpeg -nostdin -v error -xerror -i "review-v1.mp4" -f null -
ffprobe -v error -show_streams -of json "review-v1.mp4"
```

The helper decodes the source and buffers branches, so prefer short clips and a small number of ranges. For long interviews or many selects use the editor's timeline. It checks frame count, track presence and duration before linking the rendered file into place. If an output exists, inspect it or choose another version. Never overwrite the source.

Review the joins at cumulative timeline durations, here around 2.5 and 6 seconds. Watch a little before and after each cut. If a sentence lands awkwardly, move the source boundary and render a new version. Where playback is unavailable, inspect decoded frames and clearly mark audio or motion review pending.
