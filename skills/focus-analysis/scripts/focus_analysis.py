"""Task Session Continuity Review for explicitly selected data."""

from skills.video_review_runtime.scripts.measurements import main
from skills.video_review_runtime.scripts.time_records import longest_streak, state_totals, status_windows


def summarize(source):
    statuses = ("task", "interruption", "break")
    rows = status_windows(source, statuses)
    returns = [right[0] for left, right in zip(rows, rows[1:])
               if left[1] == right[0] and left[2] == "interruption" and right[2] == "task"]
    return {**state_totals(rows, statuses), "longest_uninterrupted_task_s": longest_streak(rows, "task"),
            "return_from_interruption_s": returns}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("focus-analysis", lambda: main('Task session continuity review', summarize)))
