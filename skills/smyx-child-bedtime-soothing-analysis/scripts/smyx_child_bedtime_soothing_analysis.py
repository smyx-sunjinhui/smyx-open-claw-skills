"""Bedtime routine review from reviewed observations."""

from skills.video_review_runtime.scripts.measurements import main
from skills.video_review_runtime.scripts.time_records import status_windows, state_totals, longest_streak


def summarize(source):
    states = ("reading", "quiet_activity", "settling")
    rows = status_windows(source, states)
    summary = state_totals(rows, states)
    first_settling = next((start for start, _, state in rows if state == "settling"), None)
    return {**summary, "routine_span_s": round(rows[-1][1] - rows[0][0], 3),
            "first_settling_elapsed_s": None if first_settling is None else round(first_settling - rows[0][0], 3)}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-child-bedtime-soothing-analysis", lambda: main('Bedtime routine review', summarize)))
