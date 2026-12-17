"""Keep stationary and moving carrier breathing counts separate."""
from skills.video_review_runtime.scripts.measurements import bounded, main, one_of
from skills.video_review_runtime.scripts.time_records import cycle_summary, ordered_windows


def summarize(path):
    seconds = bounded(0, 1e8)
    windows = ordered_windows(path, {"start_s": seconds, "end_s": seconds,
                                     "breathing_cycles": bounded(0, 1e5, int),
                                     "carrier_state": one_of("stationary", "moving")})
    stationary = [(a, b, n) for a, b, n, state in windows if state == "stationary"]
    moving = [(a, b, n) for a, b, n, state in windows if state == "moving"]
    return {"stationary": cycle_summary(stationary), "moving": cycle_summary(moving),
            "stationary_windows": len(stationary), "moving_windows": len(moving)}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-pet-carrier-respiratory-rate-analysis", lambda: main('Pet carrier breathing count review', summarize)))
