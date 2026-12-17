"""Locate candidate cough or sneeze sounds in selected audio."""
from skills.video_review_runtime.scripts.sound_classifier import main

if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-sneeze-cough-detection-analysis", lambda: main('Cough and sneeze sound review', {'Cough': 0.22, 'Sneeze': 0.22})))
