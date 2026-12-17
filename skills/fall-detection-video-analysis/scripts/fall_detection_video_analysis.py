"""Review visible downward torso motion in a selected clip."""
from skills.video_review_runtime.scripts.pose_review import main

if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("fall-detection-video-analysis", lambda: main(video=True)))
