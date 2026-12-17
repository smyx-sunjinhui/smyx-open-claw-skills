"""Check durations in an explicitly supplied timestamp-only record."""
from skills.video_review_runtime.scripts.measurements import bounded, main
from skills.video_review_runtime.scripts.time_records import ordered_windows


def configure(parser):
    parser.add_argument("--review-duration-min", type=bounded(0.1, 1440))


def summarize(path, review_duration_min):
    seconds = bounded(0, 1e8)
    windows = ordered_windows(path, {"start_s": seconds, "end_s": seconds})
    durations = [(end - start) / 60 for start, end in windows]
    flagged = [] if review_duration_min is None else [
        i for i, duration in enumerate(durations, 1) if duration > review_duration_min]
    return {"events": len(durations), "event_durations_min": [round(duration, 3) for duration in durations],
            "longest_min": round(max(durations), 3), "over_user_review_duration_event_numbers": flagged,
            "user_review_duration_min": review_duration_min}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-elderly-toilet-time-abnormal-analysis", lambda: main('Timestamp-only visit durations', summarize, configure=configure)))
