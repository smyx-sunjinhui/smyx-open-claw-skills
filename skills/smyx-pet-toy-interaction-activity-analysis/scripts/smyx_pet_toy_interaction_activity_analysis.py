"""Pet Toy Interaction Review for user-selected local media."""

from skills.video_review_runtime.scripts.engine import main

PROFILE = {'title': 'Pet Toy Interaction Review',
 'task': 'Check whether a pet visibly touches or holds a clearly distinguishable toy. Proximity alone '
         'is not contact.',
 'choices': {'contact': ('Pet visibly touching or holding a toy', '可见宠物接触或叼着玩具'),
             'nearby': ('Pet and toy visible without confirmed contact', '可见宠物与玩具，未确认接触'),
             'no_toy': ('No toy confirmed', '未确认玩具'),
             'unclear': ('Not clear from the provided image or frames', '所选画面证据不足')},
 'review': 'Activity duration needs a continuous view.',
 'review_zh': '活动持续时间需用连续画面复核。',
 'allow_photo': True,
 'single_frame': True}

if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-pet-toy-interaction-activity-analysis", lambda: main(PROFILE)))
