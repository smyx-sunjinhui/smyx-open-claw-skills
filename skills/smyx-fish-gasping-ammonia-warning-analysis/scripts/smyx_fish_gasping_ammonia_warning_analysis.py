"""Summarize separate fish surface observations and measured water assay values."""
from skills.video_review_runtime.scripts.measurements import bounded, main
from skills.video_review_runtime.scripts.time_records import ordered_records


def configure(parser):
    parser.add_argument("--review-mg-l", type=bounded(0, 1000), required=True)


def optional_measure(text):
    return bounded(0, 1000)(text) if text else None


def optional(value_parser):
    def read(text):
        return value_parser(text) if text else None
    return read


def summarize(path, review_mg_l):
    rows = ordered_records(path, {"elapsed_s": bounded(0, 1e8), "observed_s": optional(bounded(1, 3600)),
                                  "surface_events": optional(bounded(0, 100000, int)),
                                  "ammonia_as_n_mg_l": optional_measure}, minimum=1)
    observed = []
    measured = []
    for when, duration, events, concentration in rows:
        if (duration is None) != (events is None) or duration is None and concentration is None:
            raise ValueError("Each row needs a measurement, or both an observation time and event count.")
        if duration is not None:
            observed.append((when, duration, events))
        if concentration is not None:
            measured.append((when, concentration))
    if any(left[0] + left[1] > right[0] for left, right in zip(observed, observed[1:])):
        raise ValueError("Observation windows must not overlap.")
    seconds = sum(row[1] for row in observed)
    events = sum(row[2] for row in observed)
    return {"surface_events": events, "observed_seconds": round(seconds, 3),
            "surface_events_per_minute": round(60 * events / seconds, 3) if seconds else None,
            "ammonia_measurements": len(measured),
            "measurements_at_or_above_limit": [{"elapsed_s": when, "ammonia_as_n_mg_l": value}
                                               for when, value in measured if value >= review_mg_l]}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-fish-gasping-ammonia-warning-analysis", lambda: main('Fish surface and instrument log', summarize, configure=configure)))
