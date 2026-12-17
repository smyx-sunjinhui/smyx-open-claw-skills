"""Review the selected local media."""

from skills.video_review_runtime.scripts.engine import main


PROFILE = {'title': 'Reptile Tail Tip Shape Review',
 'task': 'Inside this crop trace the attached scaly tapering tail toward its narrow end. '
         'Label split only if two attached strands of matching tail texture clearly form a Y '
         'at the end. Label single when one tapering tail ends in one tip. Shadows, edges of '
         'the floor and toes are not tail tips. If tip detail is cut off or hidden select '
         'unclear.',
 'choices': {'split': ('Two attached outlines form a split tip', '可见连接在一起的尾尖分支'),
             'single': ('One continuous visible tail tip', '可见单个连续尾尖'),
             'unclear': ('The selected view is inconclusive', '所选画面证据不足')},
 'review': 'Review another angle when the tip is hidden or overlaps the background.',
 'review_zh': '尾尖遮挡或与背景重合时，请换角度复核。',
 'region': True,
 'allow_photo': True,
 'single_frame': True,
 'photo_edge': 640,
 'video_edge': 512}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-reptile-tail-loss-detection-analysis", lambda: main(PROFILE)))
