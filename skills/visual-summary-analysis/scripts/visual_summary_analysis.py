"""Visual Summary for a user-selected local video."""

from skills.video_review_runtime.scripts.engine import main

PROFILE = {'title': 'Visual Summary',
 'task': 'Select the primary visible subject across the frames. Fruit on a plant counts as plant. '
         'Ignore incidental backgrounds.',
 'choices': {'animal': ('Animal', '动物'),
             'plant': ('Plant', '植物'),
             'person': ('Person visible', '可见人物'),
             'vehicle': ('Vehicle', '车辆'),
             'object': ('Object', '物体'),
             'landscape': ('Landscape or surroundings', '自然景观或环境'),
             'unclear': ('Unclear in the sampled frames', '抽样画面证据不足')},
 'review': 'Continuous events and off-camera details need review.',
 'review_zh': '连续事件与画面外的信息需复核。'}

if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("visual-summary-analysis", lambda: main(PROFILE)))
