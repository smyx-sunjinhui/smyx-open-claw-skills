"""Boundary approach log from reviewed observations."""

from skills.video_review_runtime.scripts.measurements import bounded, main
from skills.video_review_runtime.scripts.time_records import ordered_records


def configure(parser):
    parser.add_argument("--threshold-m", type=bounded(0, 100), default=1.0)


def summarize(source, *, threshold_m):
    observations = ordered_records(source, {"time_s": bounded(0, 86400),
                                            "distance_m": bounded(-1000, 1000)})
    entries = [{"time_s": right[0], "distance_m": right[1]}
               for left, right in zip(observations, observations[1:]) if left[1] > threshold_m >= right[1]]
    return {"threshold_m": threshold_m, "initial_within_threshold": observations[0][1] <= threshold_m,
            "threshold_crossings": entries, "observed_inside": any(distance < 0 for _, distance in observations)}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("stranger-approach-warning-analysis", lambda: main('Boundary approach log', summarize, configure=configure)))
