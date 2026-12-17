"""Summarize observed desk posture intervals and continuous seated bouts."""
from skills.video_review_runtime.scripts.measurements import bounded, main
from skills.video_review_runtime.scripts.time_records import longest_streak, state_totals, status_windows

STATES = ("seated", "standing", "moving", "unobserved")


def configure(parser):
    parser.add_argument("--review-minutes", type=bounded(1, 720), required=True)


def summarize(path, review_minutes):
    rows = status_windows(path, STATES)
    longest = longest_streak(rows, "seated")
    return {**state_totals(rows, STATES), "longest_seated_seconds": longest,
            "seated_bout_reaches_review_minutes": longest >= review_minutes * 60}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-office-worker-posture-warning-analysis", lambda: main('Desk posture interval review', summarize, configure=configure)))
