"""Measure the relative width and opening of a mouth in a fixed-view clip."""

import argparse
import base64
import io
import json
from math import hypot
from pathlib import Path
import subprocess
import sys

from skills.video_review_runtime.scripts.engine import ReviewError, sample_video
from skills.video_review_runtime.scripts.visual_models import mediapipe_image, read_pinned_model

MODEL_SIZE = 3_758_596
MODEL_DIGEST = "64184e229b263107bc2b804c6625db1341ff2bb731874b0bcc2fe6544e0bc9ff"
SAMPLE_INTERVAL = 0.25


def mouth_geometry(face, size):
    width, height = size
    eyes = [face[33], face[263]]
    if any(not (0 < eye.x < 1 and 0 < eye.y < 1) for eye in eyes):
        return None
    width_axis = (eyes[1].x - eyes[0].x) * width
    height_axis = (eyes[1].y - eyes[0].y) * height
    span = hypot(width_axis, height_axis)
    if span < 25 or width_axis < 0.86 * span:
        return None

    def position(index):
        point = face[index]
        if not (0 < point.x < 1 and 0 < point.y < 1):
            raise ValueError("Landmark outside the frame.")
        dx, dy = (point.x - eyes[0].x) * width, (point.y - eyes[0].y) * height
        return (100 * (dx * width_axis + dy * height_axis) / span ** 2,
                100 * (dy * width_axis - dx * height_axis) / span ** 2)

    try:
        nose_x, _ = position(1)
        left, _ = position(61)
        right, _ = position(291)
        _, upper = position(13)
        _, lower = position(14)
    except ValueError:
        return None
    if not (20 <= nose_x <= 80 and 0 < right - left < 150 and -3 <= lower - upper < 100):
        return None
    return {"mouth_width_pct_of_eye_span": round(right - left, 2),
            "mouth_opening_pct_of_eye_span": round(max(0.0, lower - upper), 2)}


def observe(path, model):
    import mediapipe as mp
    from PIL import Image

    frames = sample_video(path, frame_limit=48, edge=384, sample_seconds=SAMPLE_INTERVAL)
    vision = mp.tasks.vision
    options = vision.FaceLandmarkerOptions(base_options=mp.tasks.BaseOptions(model_asset_buffer=model), num_faces=2)
    timeline = []
    baseline = None
    with vision.FaceLandmarker.create_from_options(options) as detector:
        for index, encoded in enumerate(frames):
            with Image.open(io.BytesIO(base64.b64decode(encoded))) as frame:
                faces = detector.detect(mediapipe_image(frame.convert("RGB"))).face_landmarks
                measurement = mouth_geometry(faces[0], frame.size) if len(faces) == 1 else None
            seconds = index * SAMPLE_INTERVAL
            if measurement is None:
                timeline.append({"seconds": seconds, "state": "unusable"})
                continue
            if baseline is None:
                baseline = seconds
            timeline.append({"seconds": seconds, "state": "measured", **measurement})
    usable = sum(sample["state"] == "measured" for sample in timeline)
    return {"analysis_status": "reviewed" if usable >= 2 else "insufficient_view",
            "frames_sampled": len(timeline), "frames_usable": usable,
            "reference_seconds": baseline if usable >= 2 else None, "timeline": timeline}


def main():
    parser = argparse.ArgumentParser(description="Visible mouth movement timeline")
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--model", type=Path, required=True)
    parser.add_argument("--consent", action="store_true")
    args = parser.parse_args()
    if not args.consent:
        parser.error("Ask for explicit approval before reading the selected recording.")
    try:
        result = observe(args.input, read_pinned_model(args.model, MODEL_SIZE, MODEL_DIGEST))
    except (ImportError, OSError, RuntimeError, ValueError, ReviewError, subprocess.TimeoutExpired) as error:
        print(str(error) or "The selected video could not be reviewed.", file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, allow_nan=False))
    return 0


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("stroke-risk-screening-analysis", lambda: main()))
