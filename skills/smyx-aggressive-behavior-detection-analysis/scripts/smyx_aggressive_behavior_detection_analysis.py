"""Measure projected spacing of visible goat heads in a photograph."""

from math import dist
from pathlib import Path

from PIL import Image, ImageStat

from skills.video_review_runtime.scripts.measurements import bounded
from skills.video_review_runtime.scripts.photo_regions import crop, main, region
from skills.video_review_runtime.scripts.visual_models import read_pinned_model

MODEL_SIZE = 54_478_120
MODEL_SHA256 = "1cfd1c86e0d9e5d5f95178bcd95ee9a4e8386a624cd3c57519f27ff58cac7f28"
EYE_SCORE = 0.60


def configure(parser):
    parser.add_argument("--second", type=region, required=True)
    parser.add_argument("--near-pct", type=bounded(1, 50), required=True)
    parser.add_argument("--model", type=Path, required=True)


def project(photo, selected, session):
    import numpy as np

    width, height = photo.size
    left, top, right, bottom = [value * size / 100 for value, size in
                                zip(selected, (width, height, width, height))]
    extent = 1.25 * max(right - left, bottom - top)
    origin_x = (left + right - extent) / 2
    origin_y = (top + bottom - extent) / 2
    sampled = photo.transform((256, 256), Image.Transform.AFFINE,
                              (extent / 256, 0, origin_x, 0, extent / 256, origin_y),
                              resample=Image.Resampling.BILINEAR)
    means = np.asarray((123.675, 116.28, 103.53), dtype=np.float32)
    scales = np.asarray((58.395, 57.12, 57.375), dtype=np.float32)
    tensor = ((np.asarray(sampled, dtype=np.float32) - means) / scales).transpose(2, 0, 1)[None]
    output_x, output_y = session.run(["simcc_x", "simcc_y"], {"input": tensor})
    x, y = output_x[0, :2], output_y[0, :2]
    scores = np.minimum(x.max(axis=1), y.max(axis=1))
    points = list(zip(origin_x + x.argmax(axis=1) * extent / 512,
                      origin_y + y.argmax(axis=1) * extent / 512))
    if not np.all(np.isfinite(scores) & (scores >= EYE_SCORE)):
        return None
    if dist(*points) < max(3, min(width, height) * 0.003):
        return None
    if not all(left <= px <= right and top <= py <= bottom for px, py in points):
        return None
    return tuple((a + b) / 2 for a, b in zip(*points))


def overlap_fraction(first, second):
    a, b, c, d = first
    w, x, y, z = second
    overlap = max(0, min(c, y) - max(a, w)) * max(0, min(d, z) - max(b, x))
    return overlap / min((c - a) * (d - b), (y - w) * (z - x))


def inspect(first_patch, *, photo, selected_region, second, near_pct, model):
    import onnxruntime as ort

    other_patch = crop(photo, second)
    if overlap_fraction(selected_region, second) >= 0.45:
        raise ValueError("Select a distinct region for each goat.")
    unclear = {"spacing": "unclear", "distance_pct_of_image_width": None, "near_threshold_pct": near_pct}
    if any(ImageStat.Stat(patch.convert("L")).stddev[0] < 8 for patch in (first_patch, other_patch)):
        return unclear

    weights = read_pinned_model(model, MODEL_SIZE, MODEL_SHA256)
    options = ort.SessionOptions()
    options.intra_op_num_threads = 2
    try:
        session = ort.InferenceSession(weights, options, providers=["CPUExecutionProvider"])
        first = project(photo, selected_region, session)
        other = project(photo, second, session)
    except (ort.capi.onnxruntime_pybind11_state.Fail, ort.capi.onnxruntime_pybind11_state.RuntimeException) as error:
        raise ValueError("The selected model could not process this image.") from error

    if first is None or other is None:
        return unclear
    distance = dist(first, other) / photo.width * 100
    return {"spacing": "near_in_image" if distance <= near_pct else "apart_in_image",
            "distance_pct_of_image_width": round(distance, 2), "near_threshold_pct": near_pct}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-aggressive-behavior-detection-analysis", lambda: main('Goat head spacing in a photograph', inspect, configure)))
