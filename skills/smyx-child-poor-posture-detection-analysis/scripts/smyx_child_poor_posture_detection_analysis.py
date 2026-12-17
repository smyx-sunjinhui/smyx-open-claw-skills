"""Measure visible torso tilt in a user-confirmed seated segment."""

import argparse
import json
from pathlib import Path
import subprocess
import sys

from skills.video_review_runtime.scripts.engine import ReviewError, sample_video
from skills.video_review_runtime.scripts.measurements import bounded
from skills.video_review_runtime.scripts.pose_review import (
    FRAME_LIMIT, SAMPLE_INTERVAL, frames_as_postures, load_model,
)


def main():
    parser = argparse.ArgumentParser(description="Seated torso angle review")
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--model", required=True, type=Path)
    parser.add_argument("--start-s", required=True, type=bounded(0, 12))
    parser.add_argument("--end-s", required=True, type=bounded(0, 12))
    parser.add_argument("--min-lean-deg", required=True, type=bounded(1, 90))
    parser.add_argument("--consent", action="store_true")
    args = parser.parse_args()
    if not args.consent:
        parser.error("Ask for explicit approval before reading the selected video.")
    if args.end_s - args.start_s < 0.5:
        parser.error("Choose a seated observation window at least 0.5 seconds long.")
    try:
        frames = sample_video(args.input, frame_limit=FRAME_LIMIT, edge=320, sample_seconds=SAMPLE_INTERVAL)
        selected = [(idx * SAMPLE_INTERVAL, frame) for idx, frame in enumerate(frames)
                    if args.start_s <= idx * SAMPLE_INTERVAL < args.end_s]
        if not selected:
            raise ValueError("The selected window has no frames within the clip.")
        series = frames_as_postures((frame for _, frame in selected), load_model(args.model), floor=0.9)
        visible = [(when, 90 - obs["torso_angle_deg"])
                   for (when, _), obs in zip(selected, series) if obs is not None]
        result = {"analysis_status": "reviewed", "sampled_frames": len(selected),
                  "visible_torso_frames": len(visible),
                  "above_lean_threshold_s": [when for when, degrees in visible if degrees >= args.min_lean_deg]}
    except (ImportError, OSError, RuntimeError, ValueError, ReviewError, subprocess.TimeoutExpired) as error:
        print(str(error) or "Could not review the supplied clip and local model.", file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, allow_nan=False))
    return 0


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-child-poor-posture-detection-analysis", lambda: main()))
