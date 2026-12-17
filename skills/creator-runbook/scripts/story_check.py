"""Check a suspense edit's declared timing and extract review stills from its master."""
import argparse
import json
import math
from pathlib import Path
import subprocess

import delivery
import series
import studio

CUES = ("opening", "clue", "mechanism", "reveal", "return", "last_word_end")
NOTES = ("question", "clue", "mechanism", "answer", "limit", "decision", "closing")


def validate(story, duration):
    if not isinstance(story, dict) or not delivery.evidence_url(story.get("source")):
        raise ValueError("Link the original evidence with an HTTPS URL.")
    for name in NOTES:
        note = story.get(name)
        if not isinstance(note, str) or not note.strip():
            raise ValueError(f"Missing story detail: {name}")
    times = story.get("seconds")
    if not isinstance(times, dict):
        raise ValueError("Save cue times in seconds.")
    previous = -1
    for name in CUES:
        t = times.get(name)
        if type(t) not in (float, int) or not math.isfinite(t) or t <= previous:
            raise ValueError(f"Expected increasing, finite cue times at {name}")
        previous = t
    if times["opening"] != 0:
        raise ValueError("Check the very first frame at zero.")
    if duration - previous < 0.10:
        raise ValueError("Leave at least 100 ms after the last word in the master.")
    return {name: times[name] for name in CUES}


def inspect(root, key):
    project = studio.project_dir(root, key)
    movie = studio.inside(project, project / "production/master.mp4")
    streams = delivery.probe(movie)
    video = next((s for s in streams if s["codec_type"] == "video"
                  and not s.get("disposition", {}).get("attached_pic")), None)
    audio = next((s for s in streams if s["codec_type"] == "audio"), None)
    if not video or not audio:
        raise ValueError("Supply a master with picture and audio.")
    duration = min(float(s["duration"]) for s in (video, audio))
    story = series.read(project, project / "review/story.json")
    cues = validate(story, duration)
    folder = studio.inside(project, project / "review/story-frames")
    folder.mkdir(parents=True, exist_ok=True)
    for index, (name, t) in enumerate(cues.items()):
        path = studio.inside(folder, folder / f"{index:02}-{name}.jpg")
        # Capture one frame from this master even when previous proofs exist.
        frame = subprocess.check_output([
            "ffmpeg", "-v", "error", "-ss", str(t), "-i", str(movie),
            "-frames:v", "1", "-vf", "scale=432:-2", "-f", "image2pipe", "-c:v", "mjpeg", "-"
        ], timeout=60)
        if not frame:
            raise ValueError(f"No frame at {name}")
        path.write_bytes(frame)
    return folder


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project")
    parser.add_argument("--desk", type=Path, default=Path.home() / ".creator-runbook")
    args = parser.parse_args()
    try:
        folder = inspect(args.desk.expanduser().resolve(), args.project)
        print(f"Inspect six frames in {folder}. Play the full export with sound and muted.")
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as error:
        parser.error(str(error))
