"""Visible Object Review for a user-selected local video."""

from skills.video_review_runtime.scripts.engine import main

PROFILE = {'title': 'Visible Object Review',
 'task': 'Classify the clearly visible main object or living subject. Use unclear if it is too small '
         'or obscured.',
 'choices': {'animal': ('Animal visible', '可见动物'),
             'plant': ('Plant visible', '可见植物'),
             'person': ('Person visible', '可见人物'),
             'vehicle': ('Vehicle visible', '可见车辆'),
             'object': ('Inanimate object visible', '可见物体'),
             'unclear': ('Unclear in the sampled frames', '抽样画面证据不足')},
 'review': 'Review the original clip for precise identity, location and counts.',
 'review_zh': '物体的具体种类、位置与数量需查看原视频。'}

if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("basic-object-detection-analysis", lambda: main(PROFILE)))
