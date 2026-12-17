"""Crop Insect Appearance Review for user-selected local media."""

from skills.video_review_runtime.scripts.engine import main

PROFILE = {'title': 'Crop Insect Appearance Review',
 'task': 'Inspect the leaf. Choose cluster if several insect bodies or recognizable clustered aphids '
         'are clearly visible, one if a single insect body is visible, and absent if only a leaf or '
         'leaf marks are visible.',
 'choices': {'cluster': ('Several small insect bodies visible on the crop', '作物表面可见多只聚集小虫'),
             'one': ('A single insect body visible', '可见单只虫体'),
             'absent': ('No distinct insect body confirmed', '未确认可辨的虫体'),
             'unclear': ('Not clear from the provided image or frames', '所选画面证据不足')},
 'review': 'Verify insect species and crop treatment using multiple angles and field context.',
 'review_zh': '虫种与实际管理方式需结合局部近照和田间观察。',
 'allow_photo': True,
 'single_frame': True,
 'photo_edge': 640}

if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-crop-pest-identification-analysis", lambda: main(PROFILE)))
