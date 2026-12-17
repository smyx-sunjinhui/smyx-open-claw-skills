"""Estimate a photographed sample span from user-marked ruler endpoints."""

import argparse
import json
from math import hypot
from pathlib import Path
import sys

from skills.phone_vision_runtime.scripts.runner import ReviewError, read_photo
from skills.video_review_runtime.scripts.measurements import bounded


def endpoints(value):
    try:
        coordinates = tuple(map(float, value.split(",")))
    except ValueError:
        coordinates = ()
    if len(coordinates) != 4:
        raise argparse.ArgumentTypeError("Use x1,y1,x2,y2 for each pair of endpoints.")
    return coordinates


def span(pair, width, height):
    left, top, right, bottom = pair
    if not (0 <= left < width and 0 <= right < width and 0 <= top < height and 0 <= bottom < height):
        raise ValueError("Mark both endpoints within the oriented photograph.")
    distance = hypot(right - left, bottom - top)
    if distance < 5:
        raise ValueError("Choose clearly separated endpoints at least 5 pixels apart.")
    return distance


def main():
    parser = argparse.ArgumentParser(description="Ruler-referenced photograph measurement")
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--segment", type=endpoints, required=True)
    parser.add_argument("--ruler", type=endpoints, required=True)
    parser.add_argument("--ruler-mm", type=bounded(0.1, 1000), required=True)
    parser.add_argument("--consent", action="store_true")
    args = parser.parse_args()
    if not args.consent:
        parser.error("Ask for explicit approval before reading the selected photograph.")
    try:
        width, height = read_photo(args.input).size
        measure_px = span(args.segment, width, height)
        scale_px = span(args.ruler, width, height)
    except (ImportError, OSError, ValueError, ReviewError) as error:
        print(str(error) or "Cannot measure the selected photograph.", file=sys.stderr)
        return 1
    print(json.dumps({"analysis_status": "reviewed", "image_px": [width, height],
                      "scale_mm": args.ruler_mm, "segment_px": round(measure_px, 2),
                      "estimated_span_mm": round(args.ruler_mm * measure_px / scale_px, 2)}, allow_nan=False))
    return 0


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-reptile-excrement-analysis-analysis", lambda: main()))
