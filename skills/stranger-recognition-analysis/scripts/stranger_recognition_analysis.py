from skills.video_review_runtime.scripts.face_review import main


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("stranger-recognition-analysis", lambda: main('Unmatched portrait review', include_label=False)))
