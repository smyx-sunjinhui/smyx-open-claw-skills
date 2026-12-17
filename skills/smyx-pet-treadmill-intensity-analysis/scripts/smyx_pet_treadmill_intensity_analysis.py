"""Summarize measured treadmill speed and optional pulse readings."""
from skills.video_review_runtime.scripts.measurements import bounded, main
from skills.video_review_runtime.scripts.time_records import ordered_records


def pulse(text):
    return bounded(1, 500)(text) if text else None


def configure(parser):
    parser.add_argument("--max-gap-s", required=True, type=bounded(0.001, 600))


def summarize(path, max_gap_s):
    rows = ordered_records(path, {"elapsed_s": bounded(0, 1e8), "speed_m_s": bounded(0, 100),
                                  "heart_bpm": pulse})
    covered = distance = 0.0
    for (start, left, _), (end, right, _) in zip(rows, rows[1:]):
        if end - start <= max_gap_s:
            covered += end - start
            distance += (left + right) * (end - start) / 2
    pulses = [rate for _, _, rate in rows if rate is not None]
    return {"covered_seconds": round(covered, 6),
            "missing_gap_seconds": round(max(0.0, rows[-1][0] - rows[0][0] - covered), 6),
            "estimated_belt_distance_m": round(distance, 6) if covered else None,
            "peak_speed_m_s": max(speed for _, speed, _ in rows),
            "measured_pulse_samples": len(pulses), "measured_pulse_min_bpm": min(pulses, default=None),
            "measured_pulse_max_bpm": max(pulses, default=None)}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-pet-treadmill-intensity-analysis", lambda: main('Measured pet treadmill session', summarize, configure=configure)))
