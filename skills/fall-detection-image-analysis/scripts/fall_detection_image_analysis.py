"""Review visible torso and floor positions in a selected image."""
from skills.video_review_runtime.scripts.pose_review import main

if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("fall-detection-image-analysis", lambda: main(video=False)))
