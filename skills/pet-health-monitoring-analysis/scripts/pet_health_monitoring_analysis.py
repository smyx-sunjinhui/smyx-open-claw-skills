"""Pet Daily Care Observation Log for explicitly selected data."""

from skills.video_review_runtime.scripts.measurements import bounded, main, one_of, records


DAYS = ("day_1", "day_2")
STATES = ("rest", "move", "eat", "drink")


def summarize(source):
    seconds = bounded(0, 86400)
    rows = records(source, {"day": one_of(*DAYS), "start_s": seconds, "end_s": seconds,
                           "state": one_of(*STATES)}, numeric_only=False)
    daily = {}
    for day in DAYS:
        windows = [(start, end, state) for mark, start, end, state in rows if mark == day]
        if not windows or any(end <= start for start, end, _ in windows):
            raise ValueError("Supply observations with positive duration for both days.")
        if any(left[1] > right[0] for left, right in zip(windows, windows[1:])):
            raise ValueError("Order intervals within each day and avoid overlaps.")
        totals = dict.fromkeys(STATES, 0.0)
        for start, end, state in windows:
            totals[state] += end - start
        coverage = sum(totals.values())
        daily[day] = {"observed_s": round(coverage, 3),
                      "state_share_pct": {state: round(100 * duration / coverage, 3) for state, duration in totals.items()}}
    return {"recorded_days": daily}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("pet-health-monitoring-analysis", lambda: main('Pet daily care observation log', summarize)))
