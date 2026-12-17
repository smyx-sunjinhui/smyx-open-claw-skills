"""Compare selected cat photographs using markings and visual similarity."""

import argparse
import json
from pathlib import Path
import sys

from PIL import ImageStat

from skills.phone_vision_runtime.scripts.runner import ReviewError, read_photo
from skills.video_review_runtime.scripts.photo_regions import crop, region
from skills.video_review_runtime.scripts.visual_models import mediapipe_image, read_pinned_model


MODEL_SIZE = 4_117_670
MODEL_DIGEST = "bbbb4c51a55a53905af1daec995ca1aae355046f8839bb8c9f5ce9271394bc40"


def marking(photo, nose, fur):
    nx1, ny1, nx2, ny2 = nose
    fx1, fy1, fx2, fy2 = fur
    if min(nx2, fx2) > max(nx1, fx1) and min(ny2, fy2) > max(ny1, fy1):
        raise ValueError("Select distinct areas for nose and reference fur.")
    surface = ImageStat.Stat(crop(photo, nose).convert("L")).median[0]
    adjacent = ImageStat.Stat(crop(photo, fur).convert("L")).median[0]
    if not 95 <= adjacent <= 254:
        raise ValueError("Select clearly lit, light fur adjoining the nose.")
    return surface / adjacent


def compare(current, reference, args, model):
    import mediapipe as mp

    current_marking = marking(current, args.nose, args.fur)
    reference_marking = marking(reference, args.reference_nose, args.reference_fur)
    vision = mp.tasks.vision
    options = vision.ImageEmbedderOptions(base_options=mp.tasks.BaseOptions(model_asset_buffer=model), l2_normalize=True)
    with vision.ImageEmbedder.create_from_options(options) as detector:
        first = detector.embed(mediapipe_image(crop(reference, args.reference_region).resize((224, 224))))
        second = detector.embed(mediapipe_image(crop(current, args.region).resize((224, 224))))
    similarity = vision.ImageEmbedder.cosine_similarity(first.embeddings[0], second.embeddings[0])
    difference = abs(current_marking - reference_marking)
    review = "manual_review"
    if difference >= 0.30:
        review = "nose_marking_difference_visible"
    elif difference <= 0.18 and similarity >= 0.48:
        review = "similar_markings_review"
    return {"comparison_state": review, "appearance_cosine": round(similarity, 4),
            "nose_to_fur_luminance": round(current_marking, 4),
            "reference_nose_to_fur_luminance": round(reference_marking, 4),
            "relative_luminance_difference": round(difference, 4)}


def main():
    parser = argparse.ArgumentParser(description="Selected cat markings comparison")
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--reference", type=Path, required=True)
    parser.add_argument("--model", type=Path, required=True)
    for area in ("region", "nose", "fur", "reference-region", "reference-nose", "reference-fur"):
        parser.add_argument("--" + area, type=region, required=True)
    parser.add_argument("--consent", action="store_true")
    args = parser.parse_args()
    if not args.consent:
        parser.error("Ask for explicit approval before reading both selected photographs.")
    try:
        output = compare(read_photo(args.input), read_photo(args.reference), args,
                         read_pinned_model(args.model, MODEL_SIZE, MODEL_DIGEST))
    except (ImportError, OSError, RuntimeError, ValueError, ReviewError) as error:
        print(str(error) or "Cannot review the selected photographs.", file=sys.stderr)
        return 1
    print(json.dumps({"analysis_status": "reviewed", **output}, allow_nan=False))
    return 0


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("cat-face-recognition-analysis", lambda: main()))
