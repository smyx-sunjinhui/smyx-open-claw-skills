"""Report coverage from guardian-approved manual video marks."""

from skills.video_review_runtime.scripts.measurements import bounded, main, one_of
from skills.video_review_runtime.scripts.time_records import longest_streak, ordered_windows

STATES = ("clear", "blocked", "out_of_frame")


def configure(parser):
    parser.add_argument("--clip-seconds", type=bounded(0.001, 86400), required=True)


def summarize(path, clip_seconds):
    seconds = bounded(0, clip_seconds)
    fields = {"start_s": seconds, "end_s": seconds, "state": one_of(*STATES)}
    rows = ordered_windows(path, fields, end_required=clip_seconds, allow_empty=True)
    totals = dict.fromkeys(STATES, 0.0)
    unreviewed = []
    covered_until = 0.0
    for start, end, state in rows:
        if start > covered_until:
            unreviewed.append({"start_s": covered_until, "end_s": start})
        totals[state] += end - start
        covered_until = end
    if covered_until < clip_seconds:
        unreviewed.append({"start_s": covered_until, "end_s": clip_seconds})
    return {"clip_seconds": clip_seconds, "seconds_by_state": {state: round(value, 3) for state, value in totals.items()},
            "unreviewed": unreviewed, "longest_continuous_blocked_s": longest_streak(rows, "blocked")}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("infant-suffocation-warning-analysis", lambda: main('Care recording visibility log', summarize, configure=configure)))
