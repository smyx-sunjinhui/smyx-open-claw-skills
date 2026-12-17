"""Summarize logged duty station coverage without worker identity."""
from skills.video_review_runtime.scripts.measurements import main
from skills.video_review_runtime.scripts.time_records import longest_streak, state_totals, status_windows

STATES = ("covered", "uncovered", "unobserved")


def summarize(path):
    rows = status_windows(path, STATES)
    result = state_totals(rows, STATES)
    known = result["seconds_by_state"]["covered"] + result["seconds_by_state"]["uncovered"]
    result["covered_pct_of_observed"] = round(100 * result["seconds_by_state"]["covered"] / known, 3) if known else None
    result["longest_uncovered_seconds"] = longest_streak(rows, "uncovered")
    return result


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("staff-absence-detection-analysis", lambda: main('Reviewed duty station coverage', summarize)))
