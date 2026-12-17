"""Summarize reviewed beat intervals in separate time windows."""

from itertools import groupby
from math import isclose, sqrt
from statistics import mean, stdev

from skills.video_review_runtime.scripts.measurements import bounded, main
from skills.video_review_runtime.scripts.time_records import ordered_records


def configure(parser):
    parser.add_argument("--window-s", type=bounded(15, 600), default=60)


def summarize(source, *, window_s):
    rows = ordered_records(source, {"time_s": bounded(0, 86400), "interval_ms": bounded(150, 4000)})
    origin = rows[0][0]
    windows = []
    for number, observations in groupby(rows, key=lambda row: int((row[0] - origin) // window_s)):
        group = list(observations)
        intervals = [interval for _, interval in group]
        changes = [(right[1] - left[1]) ** 2 for left, right in zip(group, group[1:])
                   if isclose(right[0] - left[0], right[1] / 1000, abs_tol=0.025, rel_tol=0.04)]
        windows.append({
            "start_s": round(origin + number * window_s, 3),
            "interval_count": len(intervals),
            "consecutive_pairs": len(changes),
            "mean_ms": round(mean(intervals), 3),
            "sdnn_ms": round(stdev(intervals), 3) if len(intervals) >= 4 else None,
            "rmssd_ms": round(sqrt(mean(changes)), 3) if len(changes) >= 3 else None,
        })
    return {"window_s": window_s, "windows": windows}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-facial-hrv-trend-monitoring-analysis", lambda: main('Beat interval variability review', summarize, configure=configure)))
