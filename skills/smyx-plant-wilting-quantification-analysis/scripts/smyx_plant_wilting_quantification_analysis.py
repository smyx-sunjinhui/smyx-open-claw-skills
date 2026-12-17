"""Measure vertical changes in the visible green outline of a plant."""

import argparse
import json
import sys
from pathlib import Path

from skills.phone_vision_runtime.scripts.runner import ReviewError, encode_photo
from skills.video_review_runtime.scripts.measure import green_distribution


def main(argv=None):
    parser = argparse.ArgumentParser(description="Compare the visible green silhouette in two plant photographs.")
    parser.add_argument("--before", type=Path, required=True)
    parser.add_argument("--after", type=Path, required=True)
    parser.add_argument("--region", type=int, nargs=4, metavar=("LEFT", "TOP", "RIGHT", "BOTTOM"), default=[])
    parser.add_argument("--consent", action="store_true")
    args = parser.parse_args(argv)
    if not args.consent:
        parser.error("Confirm explicit approval to process both photos.")
    if args.region:
        left, top, right, bottom = args.region
        if not (0 <= left <= right - 10 <= 90 and 0 <= top <= bottom - 10 <= 90):
            parser.error("Enter ordered integer region boundaries between 0 and 100.")
    try:
        before = green_distribution(encode_photo(args.before, region=args.region or None))
        after = green_distribution(encode_photo(args.after, region=args.region or None))
    except (ReviewError, OSError) as error:
        print(error if isinstance(error, ReviewError) else "Check the image files.", file=sys.stderr)
        return 1
    old, new = before["vertical_green_centroid"], after["vertical_green_centroid"]
    change = round(new - old, 4) if old is not None and new is not None else None
    print(json.dumps({"analysis_status": "reviewed" if change is not None else "insufficient_visible_green",
                      "before": before, "after": after,
                      "vertical_center_change": change,
                      "review_zh": "正差表示绿色区域中心在画面中下移。请使用同机位、同取景和均匀光线复测。"}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-plant-wilting-quantification-analysis", lambda: main()))
