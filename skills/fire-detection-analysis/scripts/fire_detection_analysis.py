"""Review the selected local media."""

from skills.video_review_runtime.scripts.engine import main


PROFILE = {'title': 'Selected Clip Open-Flame Review',
 'task': 'Find an actual flame with a visible luminous tongue rising from a source. A hazy '
         'plume without luminous tongues is no flame. Ignore sunlit vegetation, glare from a '
         'bowl, light bulbs and an animal or its white coat. Choose flame only for an actual '
         'clearly visible luminous tongue, otherwise no_flame.',
 'choices': {'flame': ('An open flame shape is visible', '画面可见明火形态'),
             'no_flame': ('No open flame shape confirmed', '画面未确认明火形态'),
             'unclear': ('The selected view is inconclusive', '所选画面的证据不足')},
 'review': 'Review the original scene and use suitable site equipment for live alarm and '
           'safety.',
 'review_zh': '请回看原片判断环境条件。现场警报与安全确认依赖适用的设备和人工检查。',
 'allow_photo': True,
 'single_frame': True,
 'photo_edge': 640,
 'video_edge': 480}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("fire-detection-analysis", lambda: main(PROFILE)))
