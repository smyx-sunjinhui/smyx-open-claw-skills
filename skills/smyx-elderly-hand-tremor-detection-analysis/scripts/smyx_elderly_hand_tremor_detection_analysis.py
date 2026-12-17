"""Measure marked hand movement relative to a same-plane fixed reference."""
from math import hypot

from skills.video_review_runtime.scripts.measurements import bounded, main
from skills.video_review_runtime.scripts.time_records import ordered_records


def configure(parser):
    parser.add_argument("--px-per-mm", required=True, type=bounded(0.001, 10000))


def summarize(path, px_per_mm):
    pixel = bounded(0, 100_000)
    rows = ordered_records(path, {"elapsed_s": bounded(0, 1e8), "hand_x_px": pixel, "hand_y_px": pixel,
                                  "reference_x_px": pixel, "reference_y_px": pixel})
    points = [((x-rx)/px_per_mm, (y-ry)/px_per_mm) for _, x, y, rx, ry in rows]
    x, y = zip(*points)
    return {"samples": len(points), "horizontal_range_mm": round(max(x)-min(x), 4),
            "vertical_range_mm": round(max(y)-min(y), 4),
            "sampled_hand_path_mm": round(sum(hypot(bx-ax, by-ay)
                for (ax, ay), (bx, by) in zip(points, points[1:])), 4)}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-elderly-hand-tremor-detection-analysis", lambda: main('Marked hand displacement', summarize, configure=configure)))
