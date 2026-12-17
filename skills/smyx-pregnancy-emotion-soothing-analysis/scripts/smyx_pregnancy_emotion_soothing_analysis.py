"""Summarize paired voluntary comfort ratings for self-selected sessions."""

from collections import defaultdict
from statistics import median

from skills.video_review_runtime.scripts.measurements import bounded, csv_rows, main


FIELDS = ("activity_code", "duration_min", "before", "after")
ACTIVITIES = ("quiet_rest", "music", "conversation", "reading", "other")
rating = bounded(0, 10, parse=int)
duration = bounded(0.1, 480)


def summarize(path):
    by_activity = defaultdict(list)
    incomplete = 0
    processed = 0
    for line, (activity, minutes, before, after) in csv_rows(path, FIELDS):
        processed += 1
        if processed > 500 or activity not in ACTIVITIES:
            raise ValueError(f"Check the activity code and row limit on row {line}.")
        try:
            elapsed = duration(minutes)
            starting = rating(before) if before else None
            finishing = rating(after) if after else None
        except ValueError as error:
            raise ValueError(f"Check the duration and voluntary ratings on row {line}.") from error
        if starting is None or finishing is None:
            incomplete += 1
            continue
        by_activity[activity].append((elapsed, finishing - starting))

    if processed == 0:
        raise ValueError("Enter at least one session.")
    summaries = []
    for activity, pairs in sorted(by_activity.items()):
        changes = [change for _, change in pairs]
        summaries.append({
            "activity_code": activity,
            "completed_sessions": len(pairs),
            "total_minutes": round(sum(elapsed for elapsed, _ in pairs), 3),
            "higher_after": sum(change > 0 for change in changes),
            "unchanged_after": sum(change == 0 for change in changes),
            "lower_after": sum(change < 0 for change in changes),
            "median_change": median(changes) if len(pairs) >= 2 else None,
        })
    return {"completed_sessions": processed - incomplete, "incomplete_sessions": incomplete,
            "by_activity": summaries}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-pregnancy-emotion-soothing-analysis", lambda: main('Personal comfort-session ratings review', summarize)))
