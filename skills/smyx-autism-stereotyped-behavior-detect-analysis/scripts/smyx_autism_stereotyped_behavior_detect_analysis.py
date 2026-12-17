"""Estimate a repeat interval in a uniformly sampled accelerometer recording."""

from math import hypot, sqrt
from statistics import mean, median, pstdev

from skills.video_review_runtime.scripts.measurements import bounded, main
from skills.video_review_runtime.scripts.time_records import ordered_records


def summarize(source):
    axis = bounded(-32, 32)
    rows = ordered_records(source, {"time_s": bounded(0, 86400), "ax_g": axis, "ay_g": axis, "az_g": axis},
                           minimum=50, numeric_only=False)
    step = median(right[0] - left[0] for left, right in zip(rows, rows[1:]))
    if len(rows) > 6000 or not 0.004 <= step <= 0.1 or rows[-1][0] - rows[0][0] < 4:
        raise ValueError("Use 4 seconds or more of data at 10 to 250 Hz, with up to 6000 rows.")
    if any(abs((right[0] - left[0]) - step) > step * 0.08 for left, right in zip(rows, rows[1:])):
        raise ValueError("Choose a continuous uniformly sampled segment.")
    magnitude = [hypot(x, y, z) for _, x, y, z in rows]
    baseline = mean(magnitude)
    spread = pstdev(magnitude)
    output = {"magnitude_std_g": round(spread, 4), "sample_count": len(rows), "period_s": None}
    if spread < 0.02:
        return {**output, "motion_status": "low_variation"}
    signal = [value - baseline for value in magnitude]
    first_lag = max(2, round(0.25 / step))
    last_lag = min(len(rows) // 3, round(1.8 / step))
    correlation = []
    for lag in range(first_lag, last_lag + 1):
        left, right = signal[:-lag], signal[lag:]
        energy = sqrt(sum(v * v for v in left) * sum(v * v for v in right))
        correlation.append(sum(a * b for a, b in zip(left, right)) / energy if energy else 0.0)
    peaks = [(score, index) for index, score in enumerate(correlation[1:-1], 1)
             if score >= correlation[index - 1] and score > correlation[index + 1]]
    if not peaks or max(score for score, _ in peaks) < 0.52:
        return {**output, "motion_status": "no_reliable_period"}
    strongest = max(score for score, _ in peaks)
    score, offset = next((score, index) for score, index in peaks if score >= max(0.52, 0.90 * strongest))
    return {**output, "motion_status": "repeating_motion_candidate",
            "period_s": round((first_lag + offset) * step, 3), "periodicity_score": round(score, 4)}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-autism-stereotyped-behavior-detect-analysis", lambda: main('Accelerometer repetition review', summarize)))
