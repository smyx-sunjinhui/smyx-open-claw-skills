"""Summarize relative image change across an authorized local clip."""

from skills.video_review_runtime.scripts.engine import main


PROFILE = {"title": "Local Clip Change Timeline", "analysis": "timeline"}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("custom-timelapse-analysis", lambda: main(PROFILE)))
