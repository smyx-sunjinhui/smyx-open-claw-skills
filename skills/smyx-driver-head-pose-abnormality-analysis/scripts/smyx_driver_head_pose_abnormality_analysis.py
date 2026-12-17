"""Summarize measured head orientation intervals."""
from skills.video_review_runtime.scripts.measurements import bounded, main
from skills.video_review_runtime.scripts.time_records import ordered_windows


def configure(parser):
    parser.add_argument("--yaw-review-deg", type=bounded(1, 90), required=True)
    parser.add_argument("--down-review-deg", type=bounded(1, 90), required=True)


def summarize(path, yaw_review_deg, down_review_deg):
    seconds = bounded(0, 1e8)
    angle = bounded(-180, 180)
    rows = ordered_windows(path, {"start_s": seconds, "end_s": seconds,
                                 "yaw_deg": angle, "down_deg": bounded(-90, 90)})
    duration = 0.0
    turned = 0.0
    lowered = 0.0
    flagged = 0.0
    for start, end, yaw, down in rows:
        span = end - start
        duration += span
        side = abs(yaw) >= yaw_review_deg
        low = down >= down_review_deg
        turned += span * side
        lowered += span * low
        flagged += span * (side or low)
    return {"observed_seconds": round(duration, 3), "turned_seconds": round(turned, 3),
            "lowered_seconds": round(lowered, 3), "outside_either_limit_seconds": round(flagged, 3)}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-driver-head-pose-abnormality-analysis", lambda: main('Reviewed head direction', summarize, configure=configure)))
