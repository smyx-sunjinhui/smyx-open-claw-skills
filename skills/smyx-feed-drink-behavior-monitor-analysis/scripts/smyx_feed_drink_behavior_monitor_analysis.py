"""Review the selected local media."""

from skills.video_review_runtime.scripts.engine import main


PROFILE = {'title': 'Farm Animal Feeder and Drinker View',
 'task': 'Look only for identifiable farm equipment. Label drinker when farm animals have '
         'heads next to a recognizable waterer, such as a poultry water reservoir with a '
         'shallow drinking rim. Label feeder when farm animals are next to a recognizable '
         'food tray or feeding trough. If no man-made feed or water equipment can be seen, '
         'label no_fixture. Ground pecking and grazing alone cannot indicate a feeder.',
 'choices': {'drinker': ('Animals are beside a visible drinker', '可见畜禽位于饮水器旁'),
             'feeder': ('Animals are beside a visible feeder', '可见畜禽位于采食器旁'),
             'no_fixture': ('No feed or water equipment confirmed', '未确认采食器或饮水器'),
             'unclear': ('The selected view is inconclusive', '所选画面证据不足')},
 'review': 'Check head contact and swallowing in the original recording before measuring '
           'intake.',
 'review_zh': '采食量和饮水量需结合原视频与实测，重点复核嘴部接触及吞咽。',
 'region': False,
 'allow_photo': True,
 'single_frame': True,
 'photo_edge': 640,
 'video_edge': 512}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-feed-drink-behavior-monitor-analysis", lambda: main(PROFILE)))
