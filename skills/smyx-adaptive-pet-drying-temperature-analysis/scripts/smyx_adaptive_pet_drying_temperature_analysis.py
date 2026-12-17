"""Compare two measured drying-cycle temperature profiles."""
from collections import defaultdict

from skills.video_review_runtime.scripts.measurements import bounded, increasing, main, one_of, records


def summarize(path):
    columns = {"run": one_of("baseline", "comparison"), "elapsed_s": bounded(0, 1e8),
               "chamber_temp_c": bounded(-20, 120)}
    grouped = defaultdict(list)
    for run, time, temperature in records(path, columns, numeric_only=False):
        grouped[run].append((time, temperature))
    result = {}
    for run in ("baseline", "comparison"):
        data = grouped[run]
        if len(data) < 2 or not increasing([time for time, _ in data]):
            raise ValueError("Both runs need at least two readings at increasing elapsed times.")
        elapsed = data[-1][0] - data[0][0]
        if elapsed < 1:
            raise ValueError("Each profile must cover at least one second.")
        result[run] = {"peak_c": max(t for _, t in data), "duration_s": elapsed,
                       "average_change_c_per_min": round(60 * (data[-1][1] - data[0][1]) / elapsed, 6)}
    result["peak_difference_c"] = round(result["comparison"]["peak_c"] - result["baseline"]["peak_c"], 6)
    return result


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-adaptive-pet-drying-temperature-analysis", lambda: main('Measured drying-cycle profile comparison', summarize)))
