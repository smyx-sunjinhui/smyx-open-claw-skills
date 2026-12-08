"""Suggest playable excerpt ranges around detected laughter sounds."""

from skills.video_review_runtime.scripts.sound_classifier import main

if __name__ == "__main__":
    raise SystemExit(main("Laughter playback excerpts", {"Laughter": 0.24}, detail="playback"))
