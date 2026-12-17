"""Classroom group activity log from reviewed observations."""

from skills.video_review_runtime.scripts.measurements import bounded, main, one_of
from skills.video_review_runtime.scripts.time_records import ordered_records, ordered_windows


def summarize(source):
    seconds = bounded(0, 86400)
    count = bounded(0, 10000, int)
    rows = ordered_windows(source, {"start_s": seconds, "end_s": seconds,
                                   "present_count": count, "participating_count": count})
    present_time = participating_time = covered = 0.0
    for start, end, present, participating in rows:
        if participating > present:
            raise ValueError("Participant count cannot exceed the number present.")
        duration = end - start
        present_time += duration * present
        participating_time += duration * participating
        covered += duration
    return {"observed_seconds": round(covered, 3), "peak_present_count": max(row[2] for row in rows),
            "participation_pct": round(100 * participating_time / present_time, 3) if present_time else None}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-classroom-engagement-analysis-analysis", lambda: main('Classroom group activity log', summarize)))
