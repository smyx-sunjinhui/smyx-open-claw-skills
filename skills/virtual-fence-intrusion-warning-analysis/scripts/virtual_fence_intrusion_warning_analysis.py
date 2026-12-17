"""Record entry and exit at sampled times against an empty-zone reference."""

import argparse
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageChops

from skills.phone_vision_runtime.scripts.runner import ReviewError, encode_photo
from skills.video_review_runtime.scripts.engine import SAMPLE_SECONDS, sample_video
from skills.video_review_runtime.scripts.measure import decoded_rgb


def classify(images, empty, threshold):
    samples = []
    transitions = []
    previous = None
    for index, encoded in enumerate(images):
        with decoded_rgb(encoded) as frame:
            with frame.convert("L") as visible, ImageChops.difference(empty, visible) as difference:
                changed = sum(difference.histogram()[28:]) / (visible.width * visible.height)
        occupied = changed >= threshold
        offset = index * SAMPLE_SECONDS
        samples.append({"sample_seconds": offset, "visible_change_fraction": round(changed, 4),
                        "above_threshold": occupied})
        if previous is not None and occupied != previous:
            transitions.append({"first_sample_seconds": offset, "transition": "entered" if occupied else "left"})
        previous = occupied
    return {"samples": samples, "transitions": transitions}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Compare a selected zone to an empty reference in a fixed-camera clip.")
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--empty-reference", required=True, type=Path)
    parser.add_argument("--region", type=int, nargs=4, required=True, metavar=("LEFT", "TOP", "RIGHT", "BOTTOM"))
    parser.add_argument("--threshold", type=float, default=0.08)
    parser.add_argument("--consent", action="store_true")
    args = parser.parse_args(argv)
    if not args.consent:
        parser.error("Confirm approval to read both the clip and empty reference.")
    left, top, right, bottom = args.region
    if not (0 <= left <= right - 10 <= 90 and 0 <= top <= bottom - 10 <= 90):
        parser.error("Enter a selected region with ordered boundaries between 0 and 100.")
    if not 0.01 <= args.threshold <= 1:
        parser.error("Choose a changed area threshold between 0.01 and 1.")
    try:
        reference = encode_photo(args.empty_reference, max_edge=640, region=args.region)
        video = sample_video(args.input, region=args.region, preserve_aspect=False)
        with decoded_rgb(reference) as empty_rgb, decoded_rgb(video[0]) as sample:
            with empty_rgb.convert("L") as empty_gray:
                with empty_gray.resize(sample.size, Image.Resampling.BILINEAR) as empty:
                    result = classify(video, empty, args.threshold)
    except (OSError, ReviewError, subprocess.TimeoutExpired, ImportError) as error:
        print(error if isinstance(error, ReviewError) else "Check the local reference, clip, and installed decoder.", file=sys.stderr)
        return 1
    print(json.dumps({"analysis_status": "reviewed", **result,
                      "review_zh": "变化可来自物体、照明或镜头移动。转折以抽样时点记录，请回看原片确认经过的对象。"},
                     ensure_ascii=False))
    return 0


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("virtual-fence-intrusion-warning-analysis", lambda: main()))
