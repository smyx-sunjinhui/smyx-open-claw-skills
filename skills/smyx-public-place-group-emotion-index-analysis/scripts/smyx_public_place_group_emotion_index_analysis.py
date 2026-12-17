"""Venue Occupancy Review for explicitly selected data."""

from skills.video_review_runtime.scripts.measurements import bounded, main, one_of
from skills.video_review_runtime.scripts.time_records import ordered_records, ordered_windows


def configure(parser):
    parser.add_argument("--headcount-threshold", required=True, type=bounded(1, 100000, int))


def summarize(source, *, headcount_threshold):
    time = bounded(0, 86400)
    rows = ordered_windows(source, {"start_s": time, "end_s": time, "headcount": bounded(0, 100000, int)})
    observed = sum(end - start for start, end, _ in rows)
    threshold_windows = [{"start_s": start, "end_s": end, "headcount": people}
                         for start, end, people in rows if people >= headcount_threshold]
    return {"observed_seconds": round(observed, 3),
            "unobserved_seconds": round(max(0, rows[-1][1] - rows[0][0] - observed), 3),
            "peak_headcount": max(people for _, _, people in rows),
            "mean_headcount": round(sum((end - start) * people for start, end, people in rows) / observed, 3),
            "at_or_above_threshold": threshold_windows}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-public-place-group-emotion-index-analysis", lambda: main('Venue occupancy review', summarize, configure=configure)))
