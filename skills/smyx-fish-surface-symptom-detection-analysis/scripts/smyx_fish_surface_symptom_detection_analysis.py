"""Review the selected local media."""

from skills.video_review_runtime.scripts.engine import main


PROFILE = {'title': 'Fish Surface View Review',
 'task': 'Use flank only for a close-up of a single fish showing the continuous side outline '
         'and clearly visible fin between head and tail, occupying about a third of the '
         'image or more. A distant or partly visible fish in bright reflected light, behind '
         'aquarium plants, or along only the edge of the frame means obscured. Select absent '
         'when there is no fish.',
 'choices': {'flank': ('Fish flank and fins are visibly in view', '鱼体侧面和鳍条清楚可见'),
             'obscured': ('Glare or framing limits the surface view', '反光或取景限制了体表观察'),
             'absent': ('No fish visible', '画面未见鱼体'),
             'unclear': ('The selected view is inconclusive', '所选画面证据不足')},
 'review': 'Check additional side photographs before describing marks or changes.',
 'review_zh': '比较体表标记和变化时，请补同光线下的侧面近照。',
 'region': False,
 'allow_photo': True,
 'single_frame': True,
 'photo_edge': 640,
 'video_edge': 512}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-fish-surface-symptom-detection-analysis", lambda: main(PROFILE)))
