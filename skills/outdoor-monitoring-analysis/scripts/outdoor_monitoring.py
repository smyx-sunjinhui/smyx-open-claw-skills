"""Outdoor Scene Review for user-selected local media."""

from skills.video_review_runtime.scripts.engine import main

PROFILE = {'title': 'Outdoor Scene Review',
 'task': 'Record the most prominent visible outdoor feature: vegetation, water, road or path, or built '
         'structures. Avoid identifying people or places.',
 'choices': {'vegetation': ('Vegetation prominent', '主要可见植被'),
             'water': ('Water prominent', '主要可见水面'),
             'road': ('Road or path prominent', '主要可见道路或步道'),
             'structure': ('Built structures prominent', '主要可见建筑或设施'),
             'unclear': ('Not clear from the provided image or frames', '所选画面证据不足')},
 'review': 'Conditions outside the sampled view require other evidence.',
 'review_zh': '未入镜的环境情况请另行核对。',
 'allow_photo': True,
 'single_frame': True}

if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("outdoor-monitoring-analysis", lambda: main(PROFILE)))
