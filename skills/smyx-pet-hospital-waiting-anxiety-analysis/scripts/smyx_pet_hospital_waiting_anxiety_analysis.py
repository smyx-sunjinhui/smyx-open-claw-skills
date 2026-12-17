"""Pet waiting-room activity log from reviewed observations."""

from skills.video_review_runtime.scripts.measurements import main
from skills.video_review_runtime.scripts.time_records import status_windows, state_totals, longest_streak


def summarize(source):
    states = ("rest", "move", "handling")
    rows = status_windows(source, states)
    return {**state_totals(rows, states), "longest_moving_s": longest_streak(rows, "move")}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-pet-hospital-waiting-anxiety-analysis", lambda: main('Pet waiting-room activity log', summarize)))
