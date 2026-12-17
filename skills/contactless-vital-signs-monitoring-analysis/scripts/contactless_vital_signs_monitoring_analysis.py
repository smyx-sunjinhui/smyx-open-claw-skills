"""Review paired time-stamped pulse and respiration measurements."""

from statistics import median

from skills.video_review_runtime.scripts.measurements import bounded, main
from skills.video_review_runtime.scripts.time_records import ordered_records


def configured_rate(maximum):
    measured = bounded(1, maximum)
    return lambda value: measured(value) if value else None


def configure(parser):
    parser.add_argument("--max-gap-s", type=bounded(0.1, 600), default=3)


def describe(values):
    return {"observations": len(values), "median": median(values) if values else None,
            "min": min(values) if values else None, "max": max(values) if values else None}


def summarize(source, *, max_gap_s):
    rows = ordered_records(source, {"time_s": bounded(0, 86400), "pulse_bpm": configured_rate(320),
                                    "breaths_per_min": configured_rate(160)}, numeric_only=False)
    pulse = [p for _, p, _ in rows if p is not None]
    breaths = [b for _, _, b in rows if b is not None]
    if not (pulse or breaths):
        raise ValueError("Include at least one recorded rate.")
    gaps = [right[0] - left[0] for left, right in zip(rows, rows[1:])]
    return {"pulse_bpm": describe(pulse), "breaths_per_min": describe(breaths),
            "paired_observations": sum(p is not None and b is not None for _, p, b in rows),
            "elapsed_s": round(rows[-1][0] - rows[0][0], 3),
            "gap_count": sum(gap > max_gap_s for gap in gaps)}


def cli():
    return main("Recorded pulse and breathing rates", summarize, configure=configure)


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("contactless-vital-signs-monitoring-analysis", lambda: cli()))
