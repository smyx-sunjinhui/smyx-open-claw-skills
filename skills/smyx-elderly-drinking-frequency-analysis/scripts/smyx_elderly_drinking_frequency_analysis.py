"""Count verified cup lifts and group nearby lifts into drinking sessions."""
from skills.video_review_runtime.scripts.measurements import bounded, main
from skills.video_review_runtime.scripts.time_records import ordered_records


def configure(parser):
    parser.add_argument("--session-gap-s", required=True, type=bounded(0.001, 3600))


def summarize(path, session_gap_s):
    lifts = [time for (time,) in ordered_records(path, {"elapsed_s": bounded(0, 1e8)}, minimum=1)]
    starts = [lifts[0]]
    starts.extend(right for left, right in zip(lifts, lifts[1:]) if right - left > session_gap_s)
    return {"cup_lift_count": len(lifts), "drinking_session_count": len(starts),
            "session_start_elapsed_s": starts, "grouping_gap_s": session_gap_s}


if __name__ == "__main__":
    raise SystemExit(main("Logged cup lifts and drinking sessions", summarize, configure=configure))
