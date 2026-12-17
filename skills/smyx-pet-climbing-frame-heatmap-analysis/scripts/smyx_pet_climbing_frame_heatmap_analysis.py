"""Show where the selected fixed-camera climbing-frame footage changes."""

from skills.video_review_runtime.scripts.engine import main
from skills.video_review_runtime.scripts.measure import movement_heatmap


PROFILE = {"title": "Climbing Frame Activity Heatmap", "region": True, "preserve_aspect": False}


def observe(images):
    result = movement_heatmap(images)
    status = "reviewed" if result["frame_pairs"] else "insufficient_frames"
    return {**result, "analysis_status": status, "frames_sampled": len(images),
            "review_zh": "格子按从上到下、从左到右排列。数值表示选区画面变化占比，请结合原片复核动物活动。"}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-pet-climbing-frame-heatmap-analysis", lambda: main(PROFILE, observer=observe)))
