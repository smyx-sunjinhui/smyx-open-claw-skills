"""Compare local scene changes in labeled light-cycle clips."""

import argparse
import json
import subprocess
import sys
from pathlib import Path

from skills.phone_vision_runtime.scripts.runner import ReviewError
from skills.video_review_runtime.scripts.engine import review_timeline, sample_video


def changes(clip, region):
    timeline = review_timeline(sample_video(clip, region=region))["timeline"]
    pairwise = [window["change_from_previous"] for window in timeline[1:]]
    if not pairwise:
        raise ReviewError("Choose clips long enough for at least two samples four seconds apart.")
    return {"windows": timeline, "mean_frame_difference": round(sum(pairwise) / len(pairwise), 4)}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Compare clips labeled lights on and lights off.")
    parser.add_argument("--lights-on", type=Path, required=True)
    parser.add_argument("--lights-off", type=Path, required=True)
    parser.add_argument("--region", type=int, nargs=4, required=True, metavar=("LEFT", "TOP", "RIGHT", "BOTTOM"))
    parser.add_argument("--consent", action="store_true")
    args = parser.parse_args(argv)
    if not args.consent:
        parser.error("Ask for explicit approval to process the two selected clips first.")
    left, top, right, bottom = args.region
    if not (0 <= left <= right - 10 <= 90 and 0 <= top <= bottom - 10 <= 90):
        parser.error("Use ordered region boundaries from 0 to 100, each at least 10 percent apart.")
    try:
        result = {"analysis_status": "reviewed",
                  "lights_on": changes(args.lights_on, args.region),
                  "lights_off": changes(args.lights_off, args.region),
                  "review_zh": "画面变化可来自镜头、照明或占用区域变化。请结合多天固定机位记录复核活动节律。"}
    except (OSError, ReviewError, subprocess.TimeoutExpired, ImportError) as error:
        detail = str(error) if isinstance(error, ReviewError) else "Check the local clips and media decoder."
        print(detail, file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-reptile-circadian-activity-analysis", lambda: main()))
