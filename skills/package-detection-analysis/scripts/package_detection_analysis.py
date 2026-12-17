"""Visible Parcel Review for user-selected local media."""

from skills.video_review_runtime.scripts.engine import main

PROFILE = {'title': 'Visible Parcel Review',
 'task': 'Select a visibly distinct box, wrapped package or no confirmed parcel. Do not read any '
         'label.',
 'choices': {'box': ('Cardboard box or box-shaped parcel visible', '可见纸箱或盒状包裹'),
             'soft_parcel': ('Wrapped or bagged parcel visible', '可见软包装包裹'),
             'not_visible': ('No parcel confirmed', '未确认可见包裹'),
             'unclear': ('Not clear from the provided image or frames', '所选画面证据不足')},
 'review': 'A still view cannot confirm delivery, ownership or contents.',
 'review_zh': '投递经过、归属和内装物需另行核对。',
 'allow_photo': True,
 'single_frame': True}

if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("package-detection-analysis", lambda: main(PROFILE)))
