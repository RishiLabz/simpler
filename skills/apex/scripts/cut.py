"""Render an ordered list of [in, out] seconds from one local camera clip."""
import argparse
from fractions import Fraction
import json
import os
from pathlib import Path
import subprocess
import tempfile


def probe(path):
    raw = subprocess.check_output([
        "ffprobe", "-v", "error", "-protocol_whitelist", "file", "-f", "mov",
        "-show_streams", "-of", "json", str(path),
    ])
    streams = json.loads(raw)["streams"]
    videos = [s for s in streams if s["codec_type"] == "video"]
    audio = [s for s in streams if s["codec_type"] == "audio"]
    if len(videos) != 1 or len(audio) > 1 or videos[0]["disposition"]["attached_pic"]:
        raise ValueError("Use one video track and at most one audio track.")
    return videos[0], audio


def render(source, plan, output):
    if output.suffix.lower() != ".mp4" or os.path.lexists(output):
        raise ValueError("Choose a new .mp4 path. Existing files are protected.")
    cuts = json.loads(plan.read_text(encoding="utf-8-sig"))
    if not isinstance(cuts, list) or not 1 <= len(cuts) <= 64:
        raise ValueError("Supply 1 to 64 [in, out] pairs in seconds.")
    video, audio = probe(source)
    fps = Fraction(video["avg_frame_rate"])
    if fps <= 0 or fps != Fraction(video["r_frame_rate"]):
        raise ValueError("Use a constant frame rate source.")
    if any(abs(float(s["start_time"])) > 0.001 for s in [video, *audio]):
        raise ValueError("Use tracks aligned at zero to preserve sync.")
    duration = float(video["duration"])
    filters, labels = [], []
    total = 0
    for i, pair in enumerate(cuts):
        if (not isinstance(pair, list) or len(pair) != 2
                or not all(type(t) in (int, float) for t in pair)
                or not 0 <= pair[0] < pair[1] <= duration):
            raise ValueError(f"Invalid range at cut {i + 1}. Video length is {duration}s.")
        start, end = [round(t * fps) for t in pair]
        if start == end:
            raise ValueError(f"Cut {i + 1} is shorter than one frame after rounding.")
        total += end - start
        filters.append(f"[0:v]trim=start_frame={start}:end_frame={end},setpts=PTS-STARTPTS[v{i}]")
        labels.append(f"[v{i}]")
        if audio:
            limits = f"start={float(start / fps):.9f}:end={float(end / fps):.9f}"
            filters.append(f"[0:a]atrim={limits},asetpts=PTS-STARTPTS[a{i}]")
            labels.append(f"[a{i}]")
    tracks = "[joined][a]" if audio else "[joined]"
    filters.append(f"{''.join(labels)}concat=n={len(cuts)}:v=1:a={int(bool(audio))}{tracks}")
    # A silent one-frame segment gives concat no second timestamp to infer its length.
    filters.append(f"[joined]setpts=N/(({fps})*TB)[v]")
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        target = Path(tmp) / "review.mp4"
        subprocess.run([
            "ffmpeg", "-nostdin", "-v", "error", "-xerror", "-n",
            "-protocol_whitelist", "file", "-f", "mov", "-i", str(source),
            "-filter_complex", ";".join(filters), "-map", "[v]",
            *(["-map", "[a]", "-c:a", "aac"] if audio else []),
            "-map_metadata", "-1", "-map_chapters", "-1", "-c:v", "libx264",
            "-pix_fmt", "yuv420p", "-crf", "18", "-movflags", "+faststart", str(target),
        ], check=True)
        result, sound = probe(target)
        if (int(result["nb_frames"]) != total or bool(sound) != bool(audio)
                or any(abs(float(s["duration"]) - total / fps) > 0.06 for s in [result, *sound])):
            raise ValueError("Unexpected output timing or track count. Check the source in an editor.")
        os.link(target, output)
    print(f"Rendered {total} frames from {len(cuts)} cuts to {output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("source", "plan", "output"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    try:
        render(args.source.resolve(strict=True), args.plan, args.output)
    except (OSError, ValueError, KeyError, ZeroDivisionError, subprocess.CalledProcessError) as error:
        parser.error(str(error))
