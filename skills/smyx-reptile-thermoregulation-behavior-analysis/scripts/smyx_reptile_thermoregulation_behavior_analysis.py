"""Reptile Basking and Hiding Observation for a user-selected local video."""

from skills.video_review_runtime.scripts.engine import main

PROFILE = {'title': 'Reptile Basking and Hiding Observation',
 'task': 'Record visible movement or hiding. Choose basking only when the reptile is visibly resting '
         'under an identifiable basking light. Movement is not evidence of body temperature.',
 'choices': {'moving': ('Reptile visibly moving', '可见爬宠移动'),
             'hiding': ('Reptile visibly entering or using a shelter', '可见爬宠进入或使用躲避处'),
             'basking': ('Resting under a visible basking light', '可见爬宠在晒灯下停留'),
             'resting': ('Visible resting or stationary reptile', '可见爬宠静止或停留'),
             'unclear': ('Unclear in the sampled frames', '抽样画面证据不足')},
 'review': 'Temperature, zone preference and longer behavior patterns need separate measurements.',
 'review_zh': '体温、温区偏好和长期活动需另行测量。'}

if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-reptile-thermoregulation-behavior-analysis", lambda: main(PROFILE)))
