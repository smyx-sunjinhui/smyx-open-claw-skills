"""Group candidate audible crying into bouts for playback review."""
from skills.video_review_runtime.scripts.sound_classifier import main

if __name__ == "__main__":
    raise SystemExit(main("Candidate cry-bout timeline", {"Baby cry, infant cry": 0.22}, detail="spaced-bouts"))
