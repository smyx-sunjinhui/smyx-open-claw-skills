"""Succulent Rosette Review for user-selected local media."""

from skills.video_review_runtime.scripts.engine import main

PROFILE = {'title': 'Succulent Rosette Review',
 'task': 'Review the plant outline. Choose compact rosette, elongated visible stem, or visible surface '
         'wrinkles. Do not infer growth cause.',
 'choices': {'rosette': ('Compact rosette visible', '可见紧凑莲座形态'),
             'elongated': ('Visible elongated stem or gaps', '可见较长茎段或叶间距'),
             'wrinkled': ('Visible wrinkled leaf surface', '可见叶面褶皱'),
             'unclear': ('Not clear from the provided image or frames', '所选画面证据不足')},
 'review': 'Care conditions require growth history and environmental measurements.',
 'review_zh': '养护条件需要生长历史和环境读数。',
 'allow_photo': True,
 'single_frame': True}

if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-succulent-special-state-detection-analysis", lambda: main(PROFILE)))
