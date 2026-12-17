"""Summarize observed resting intervals without filling unknown gaps."""
from skills.video_review_runtime.scripts.measurements import main
from skills.video_review_runtime.scripts.time_records import longest_streak, state_totals, status_windows

STATES = ("resting", "active", "unobserved")


def summarize(path):
    rows = status_windows(path, STATES)
    summary = state_totals(rows, STATES)
    totals = summary["seconds_by_state"]
    known = totals["resting"] + totals["active"]
    summary["rest_pct_of_observed"] = round(100 * totals["resting"] / known, 3) if known else None
    summary["longest_rest_seconds"] = longest_streak(rows, "resting")
    return summary


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-sleep-quality-analysis-analysis", lambda: main('Reviewed pet resting log', summarize)))
