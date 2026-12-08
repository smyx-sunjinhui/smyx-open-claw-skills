"""Locate candidate breath or cough sounds in selected audio."""
from skills.video_review_runtime.scripts.sound_classifier import main

if __name__ == "__main__":
    raise SystemExit(main("Recorded breath and cough sound review", {"Cough": 0.22, "Breathing": 0.24}))
