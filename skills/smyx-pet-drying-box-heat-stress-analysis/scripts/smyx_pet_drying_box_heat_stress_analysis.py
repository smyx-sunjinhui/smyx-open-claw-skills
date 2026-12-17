"""Review instrument readings from an animal drying compartment."""
from statistics import median

from skills.video_review_runtime.scripts.measurements import bounded, main
from skills.video_review_runtime.scripts.time_records import ordered_records


def configure(parser):
    parser.add_argument("--review-above-c", required=True, type=bounded(-20, 120))


def summarize(path, review_above_c):
    rows = ordered_records(path, {"elapsed_s": bounded(0, 1e8), "chamber_temp_c": bounded(-20, 120),
                                  "relative_humidity_pct": bounded(0, 100)})
    flagged = [{"elapsed_s": t, "temperature_c": value, "relative_humidity_pct": humidity}
               for t, value, humidity in rows if value > review_above_c]
    return {"samples": len(rows), "peak_chamber_temp_c": max(value for _, value, _ in rows),
            "median_relative_humidity_pct": median(rh for _, _, rh in rows),
            "above_operator_limit_count": len(flagged), "first_above_limit_samples": flagged[:20]}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-pet-drying-box-heat-stress-analysis", lambda: main('Drying compartment readings', summarize, configure=configure)))
