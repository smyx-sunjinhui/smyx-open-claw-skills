"""Mark acoustic poultry sound candidates for playback review."""

from skills.video_review_runtime.scripts.sound_classifier import main

if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-sick-poultry-behavior-detect-analysis", lambda: main('Poultry sound playback review', {'Chicken, rooster': 0.22, 'Cluck': 0.22, 'Crowing, cock-a-doodle-doo': 0.22})))
