"""Suggest playable excerpt ranges around detected laughter sounds."""

from skills.video_review_runtime.scripts.sound_classifier import main

if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-child-happy-moment-capture-analysis", lambda: main('Laughter playback excerpts', {'Laughter': 0.24}, detail='playback')))
