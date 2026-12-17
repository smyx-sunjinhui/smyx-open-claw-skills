"""Locate candidate breath or cough sounds in selected audio."""
from skills.video_review_runtime.scripts.sound_classifier import main

if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("respiratory-symptom-recognition-analysis", lambda: main('Recorded breath and cough sound review', {'Cough': 0.22, 'Breathing': 0.24})))
