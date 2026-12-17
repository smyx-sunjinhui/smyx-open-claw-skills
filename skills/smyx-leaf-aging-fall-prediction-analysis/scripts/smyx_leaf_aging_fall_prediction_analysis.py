"""Leaf Yellowing and Detachment Review for user-selected local media."""

from skills.video_review_runtime.scripts.engine import main

PROFILE = {'title': 'Leaf Yellowing and Detachment Review',
 'task': 'Check for visibly yellow leaves, fallen or detached leaves, or predominantly green visible '
         'leaves. Do not predict timing.',
 'choices': {'yellow_leaves': ('Yellow leaves visible', '可见黄叶'),
             'detached_leaves': ('Detached leaves visibly present', '可见脱落叶片'),
             'green_leaves': ('Mainly green leaves visible', '可见以绿叶为主'),
             'unclear': ('Not clear from the provided image or frames', '所选画面证据不足')},
 'review': 'Estimate changes using comparable dated observations.',
 'review_zh': '变化趋势需要可比较的连续观测。',
 'allow_photo': True,
 'single_frame': True}

if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-leaf-aging-fall-prediction-analysis", lambda: main(PROFILE)))
