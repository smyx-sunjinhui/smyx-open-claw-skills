"""Review spacing between beats already marked by the user or an instrument."""

from decimal import Decimal
from statistics import median

from skills.video_review_runtime.scripts.measurements import bounded, main
from skills.video_review_runtime.scripts.time_records import ordered_records


def configure(parser):
    parser.add_argument("--sampling-hz", required=True, type=bounded(1, 100000, Decimal))
    parser.add_argument("--mark-gap-ms", required=True, type=bounded(1, 60000, Decimal))


def summarize(source, *, sampling_hz, mark_gap_ms):
    rows = ordered_records(source, {"sample_index": bounded(0, 1000000000, int)})
    intervals = [(right, Decimal(1000 * (right - left)) / sampling_hz)
                 for (left,), (right,) in zip(rows, rows[1:])]
    secs = [value for _, value in intervals]
    return {"annotations": len(rows), "interval_count": len(intervals),
            "shortest_ms": float(round(min(secs), 3)), "median_ms": float(round(median(secs), 3)),
            "longest_ms": float(round(max(secs), 3)),
            "ending_samples_above_gap": [index for index, duration in intervals if duration > mark_gap_ms]}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("arrhythmia-early-warning-analysis", lambda: main('Beat interval annotation review', summarize, configure=configure)))
