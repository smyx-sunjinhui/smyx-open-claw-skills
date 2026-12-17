"""Pet Activity Review for a user-selected local video."""

from skills.video_review_runtime.scripts.engine import main

PROFILE = {'title': 'Pet Activity Review',
 'task': 'Select the clearest visible activity of the pet. A nearby bowl alone is not evidence of '
         'eating or drinking.',
 'choices': {'moving': ('Pet visibly moving', '可见宠物移动'),
             'resting': ('Pet visibly resting', '可见宠物休息'),
             'eating': ('Pet visibly eating', '可见宠物进食'),
             'drinking': ('Pet visibly drinking', '可见宠物饮水'),
             'unclear': ('Unclear in the sampled frames', '抽样画面证据不足')},
 'review': 'Behavior outside the sampled frames and its cause need separate evidence.',
 'review_zh': '未采样时段的行为和原因需要其他证据。'}

if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("pet-behavior-detection-analysis", lambda: main(PROFILE)))
