"""Summarize relative image change across an authorized local clip."""

from skills.video_review_runtime.scripts.engine import main


PROFILE = {"title": "Local Clip Change Timeline", "analysis": "timeline"}


if __name__ == "__main__":
    raise SystemExit(main(PROFILE))
