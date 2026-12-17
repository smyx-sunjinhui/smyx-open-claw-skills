"""Electric Bicycle Feature Review for user-selected local media."""

from skills.video_review_runtime.scripts.engine import main

PROFILE = {'title': 'Electric Bicycle Feature Review',
 'task': 'Identify visual clues consistent with an e-bike, such as a visible battery pack, wiring or '
         'hub assembly on a two-wheeler. Do not infer the legal category.',
 'choices': {'possible_ebike': ('Bicycle with visible electric-assist clues', '自行车可见电助力相关部件'),
             'bicycle': ('Bicycle visible with unclear drive type', '可见自行车，驱动类型不清楚'),
             'other': ('Other visible object', '可见其他物体'),
             'unclear': ('Not clear from the provided image or frames', '所选画面证据不足')},
 'review': 'Confirm the exact vehicle and legal category from markings or inspection.',
 'review_zh': '请以车身标识或人工检查确认车型。',
 'allow_photo': True,
 'single_frame': True}

if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("electric-vehicle-detection-analysis", lambda: main(PROFILE)))
