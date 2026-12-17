"""Pet Presence Review for a user-selected local video."""

from skills.video_review_runtime.scripts.engine import main

PROFILE = {'title': 'Pet Presence Review',
 'task': 'Look for a clearly visible domestic cat or dog. Reject toys, bowls and reflections when no '
         'animal can be confirmed.',
 'choices': {'cat': ('Cat visible', '可见猫'),
             'dog': ('Dog visible', '可见犬'),
             'other_animal': ('Other animal visible', '可见其他动物'),
             'not_visible': ('No pet confirmed in sampled frames', '抽样画面未确认有宠物'),
             'unclear': ('Unclear in the sampled frames', '抽样画面证据不足')},
 'review': 'Presence can change between samples. Review original footage for timing.',
 'review_zh': '抽样间可能有出入，具体时间请回看原片。'}

if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("pet-detection-analysis", lambda: main(PROFILE)))
