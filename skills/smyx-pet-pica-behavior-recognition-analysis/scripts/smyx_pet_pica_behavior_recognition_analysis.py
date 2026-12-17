"""Measure distance from an annotated pet mouth point to an annotated object box."""

from math import hypot

from skills.video_review_runtime.scripts.measurements import bounded, main
from skills.video_review_runtime.scripts.time_records import ordered_records


def configure(parser):
    parser.add_argument("--max-gap-pct", required=True, type=bounded(0, 25))


def summarize(source, *, max_gap_pct):
    pct = bounded(0, 100)
    rows = ordered_records(source, {"time_s": bounded(0, 86400), "mouth_x": pct, "mouth_y": pct,
                                     "left": pct, "top": pct, "right": pct, "bottom": pct}, minimum=1)
    observations = []
    for when, x, y, left, top, right, bottom in rows:
        if left >= right or top >= bottom:
            raise ValueError("Object bounds must enclose a positive area.")
        gap = hypot(max(left - x, 0, x - right), max(top - y, 0, y - bottom))
        observations.append((when, gap))
    return {"reviewed_marks": len(observations),
            "closest_gap_pct": round(min(gap for _, gap in observations), 3),
            "within_gap_mark_s": [when for when, gap in observations if gap <= max_gap_pct]}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-pet-pica-behavior-recognition-analysis", lambda: main('Pet mouth and object geometry review', summarize, configure=configure)))
