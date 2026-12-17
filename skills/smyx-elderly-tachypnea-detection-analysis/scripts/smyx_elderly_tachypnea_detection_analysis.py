"""Breathing Marks Agreement Review for explicitly selected data."""

from decimal import Decimal
from statistics import median

from skills.video_review_runtime.scripts.measurements import bounded, increasing, main, records


seconds = bounded(0, 86400, Decimal)


def configure(parser):
    parser.add_argument("--start-s", required=True, type=seconds)
    parser.add_argument("--end-s", required=True, type=seconds)
    parser.add_argument("--tolerance-s", required=True, type=bounded(0, 5, Decimal))


def summarize(source, *, start_s, end_s, tolerance_s):
    if end_s - start_s < 1:
        raise ValueError("Provide an observation window of at least one second.")
    rows = records(source, {"annotation_a_s": seconds, "annotation_b_s": seconds})
    first, second = zip(*rows)
    if not increasing(first) or not increasing(second):
        raise ValueError("Both sets of time marks must be strictly increasing.")
    if any(not start_s <= timestamp < end_s for timestamp in (*first, *second)):
        raise ValueError("Align time marks to the supplied observation window.")
    differences = [abs(left - right) for left, right in rows]
    return {"observation_s": float(end_s - start_s), "paired_marks": len(rows),
            "marked_events_per_minute": float(round(60 * len(rows) / (end_s - start_s), 3)),
            "within_tolerance": sum(value <= tolerance_s for value in differences),
            "median_absolute_mark_difference_s": float(round(median(differences), 3))}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-elderly-tachypnea-detection-analysis", lambda: main('Breathing marks agreement review', summarize, configure=configure)))
