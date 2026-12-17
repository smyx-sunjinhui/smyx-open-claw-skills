"""Summarize the duration of a caregiver-reviewed outdoor activity log."""
from skills.video_review_runtime.scripts.measurements import main
from skills.video_review_runtime.scripts.time_records import state_totals, status_windows

STATES = ("outdoor_active", "outdoor_stationary", "indoors", "unobserved")


def summarize(path):
    rows = status_windows(path, STATES)
    summary = state_totals(rows, STATES)
    totals = summary["seconds_by_state"]
    summary["verified_outdoor_seconds"] = round(totals["outdoor_active"] + totals["outdoor_stationary"], 3)
    return summary


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-child-outdoor-activity-monitor-analysis", lambda: main('Reviewed outdoor activity log', summarize)))
