"""Locate candidate cough or sneeze sounds in selected audio."""
from skills.video_review_runtime.scripts.sound_classifier import main

if __name__ == "__main__":
    raise SystemExit(main("Cough and sneeze sound review", {"Cough": 0.22, "Sneeze": 0.22}))
