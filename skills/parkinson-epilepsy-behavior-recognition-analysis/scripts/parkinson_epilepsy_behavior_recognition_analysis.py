"""Compare visible events manually marked in two reviewed windows."""

from skills.video_review_runtime.scripts.measurements import bounded, main, one_of, records

WINDOWS = ("reference", "comparison")
SECONDS = bounded(0, 1e8)
MINIMUM_DURATION = bounded(0.001, 1e8)


def configure(parser):
    parser.add_argument("--reference-s", type=MINIMUM_DURATION, required=True)
    parser.add_argument("--comparison-s", type=MINIMUM_DURATION, required=True)


def summarize_events(events, seconds):
    last_end = 0.0
    lengths = []
    for start, end in events:
        if not last_end <= start < end <= seconds:
            raise ValueError("Use ordered, non-overlapping events inside each reviewed window.")
        lengths.append(end - start)
        last_end = end
    total = sum(lengths)
    return {"window_seconds": seconds, "event_count": len(lengths), "event_seconds": round(total, 3),
            "event_fraction": round(min(1.0, total / seconds), 4),
            "longest_event_seconds": round(max(lengths, default=0.0), 3)}


def summarize(path, reference_s, comparison_s):
    fields = {"window": one_of(*WINDOWS), "start_s": SECONDS, "end_s": SECONDS}
    groups = {name: [] for name in WINDOWS}
    for window, start, end in records(path, fields, numeric_only=False, allow_empty=True):
        groups[window].append((start, end))
    return {name: summarize_events(groups[name], duration)
            for name, duration in zip(WINDOWS, (reference_s, comparison_s))}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("parkinson-epilepsy-behavior-recognition-analysis", lambda: main('Visible movement interval comparison', summarize, configure=configure)))
