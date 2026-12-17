"""Report visible face movements from one consented local photograph."""

from skills.video_review_runtime.scripts.photo_regions import main
from skills.video_review_runtime.scripts.visual_models import mediapipe_image, read_pinned_model


MODEL_BYTES = 3_758_596
MODEL_SHA256 = "64184e229b263107bc2b804c6625db1341ff2bb731874b0bcc2fe6544e0bc9ff"
ACTIONS = {
    "mouth_corners_up": ("mouthSmileLeft", "mouthSmileRight"),
}


def review(patch, *, model, **_):
    import mediapipe as mp

    model_data = read_pinned_model(model, MODEL_BYTES, MODEL_SHA256)
    vision = mp.tasks.vision
    options = vision.FaceLandmarkerOptions(
        base_options=mp.tasks.BaseOptions(model_asset_buffer=model_data),
        num_faces=2,
        output_face_blendshapes=True,
    )
    patch.thumbnail((1024, 1024))
    try:
        with vision.FaceLandmarker.create_from_options(options) as detector:
            result = detector.detect(mediapipe_image(patch.convert("RGB")))
    except RuntimeError as error:
        raise ValueError("Face landmarks could not be evaluated on this device.") from error
    if len(result.face_blendshapes) != 1:
        return {"measurement_state": "face_visibility_insufficient", "actions": []}
    face = result.face_landmarks[0]
    if abs(face[33].x - face[263].x) * patch.width < 30:
        return {"measurement_state": "face_visibility_insufficient", "actions": []}
    scores = {item.category_name: item.score for item in result.face_blendshapes[0]}
    output = {}
    for action, landmarks in ACTIONS.items():
        if any(key not in scores for key in landmarks):
            return {"measurement_state": "face_visibility_insufficient", "actions": []}
        output[action] = round(min(scores[key] for key in landmarks), 3)
    actions = [action for action in ACTIONS if output[action] >= 0.57]
    return {"measurement_state": "reviewed", "actions": actions, "action_scores": output}


def configure(parser):
    from pathlib import Path

    parser.add_argument("--model", type=Path, required=True)


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("human-emotion-recognition-analysis", lambda: main('Visible facial movement review', review, configure)))
