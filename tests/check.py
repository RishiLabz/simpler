"""Run from any directory with Python 3.10+, ffmpeg and ffprobe on PATH."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile


SKILL = Path(__file__).resolve().parents[1] / "skills" / "apex"
RENDER = [sys.executable, str(SKILL / "scripts" / "cut.py")]
FF = ["ffmpeg", "-nostdin", "-v", "error"]


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def run(*args):
    return subprocess.run(args, check=True, stdout=subprocess.PIPE).stdout


def reject(*args):
    result = subprocess.run([*RENDER, *args], capture_output=True)
    check(result.returncode != 0 and b"Traceback" not in result.stderr, result.stderr)


def exercise(folder, sound):
    source = folder / "raw clip.mp4"
    output = folder / "first cut.mp4"
    plan = folder / "edit.json"
    audio = ["-f", "lavfi", "-i", "sine=frequency=500:duration=2"] if sound else []
    run(*FF, "-f", "lavfi", "-i",
        "color=red:s=64x48:r=20:d=1[a];color=blue:s=64x48:r=20:d=1[b];[a][b]concat=n=2",
        *audio, "-c:v", "libx264", source)
    original = source.read_bytes()
    plan.write_text("[[1.25, 1.75], [0.25, 0.75]]", encoding="utf-8")
    run(*RENDER, source, plan, output)
    info = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-of", "json", output))
    streams = info["streams"]
    check([s["codec_type"] for s in streams] == (["video", "audio"] if sound else ["video"]), streams)
    check(all(abs(float(s["duration"]) - 1) < 0.06 for s in streams), streams)
    frames = run(*FF, "-i", output, "-vf", "scale=1:1", "-pix_fmt", "rgb24", "-f", "rawvideo", "-")
    check(len(frames) == 60 and frames[2] > 200 and frames[-3] > 200, frames)
    if sound:
        pcm = run(*FF, "-i", output, "-map", "0:a", "-f", "s16le", "-")
        check(any(pcm), "audio was lost")
    first = output.read_bytes()
    reject(source, plan, output)
    reject(source, plan, source)
    check(first == output.read_bytes() and original == source.read_bytes(), "file changed")
    plan.write_text(json.dumps([[0, 0.05]] * 8), encoding="utf-8")
    rapid = folder / "rapid.mp4"
    run(*RENDER, source, plan, rapid)
    frames = run(*FF, "-i", rapid, "-vf", "scale=1:1", "-pix_fmt", "rgb24", "-f", "rawvideo", "-")
    check(len(frames) == 8 * 3, "single-frame cuts were lost")
    for bad in ("", "[]", "[[true,1]]", "[[0,1e309]]", "[[1,0]]", "[[-1,1]]", "[[0,3]]", "oops"):
        plan.write_text(bad, encoding="utf-8")
        reject(source, plan, folder / "bad.mp4")
        check(not (folder / "bad.mp4").exists(), bad)


if __name__ == "__main__":
    for sound in (False, True):
        with tempfile.TemporaryDirectory() as tmp:
            exercise(Path(tmp), sound)
    print("PASS: cut order, timing, silent and audio clips, invalid plans, overwrite protection")
