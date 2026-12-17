from skills.video_review_runtime.scripts.face_review import main


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("familiar-person-recognition-analysis", lambda: main('Approved portrait reference comparison', include_label=True)))
