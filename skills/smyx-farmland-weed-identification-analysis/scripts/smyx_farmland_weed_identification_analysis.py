"""Review the selected local media."""

from skills.video_review_runtime.scripts.engine import main


PROFILE = {'title': 'Crop Row Gap View Review',
 'task': 'Choose rows when parallel planted rows and bare aisles or soil gaps are both '
         'visually separable. Choose continuous if there is plant cover but no reliable '
         'boundaries between rows. Choose outside when the image clearly is not a field. Do '
         'not guess plant species or crop treatment.',
 'choices': {'rows': ('Distinct planted rows and gaps are visible', '可见相互分开的作物行和行间空隙'),
             'continuous': ('Plant cover without clearly separable rows', '可见植被覆盖，行边界不清'),
             'outside': ('No field view', '画面无可用田间区域'),
             'unclear': ('The selected view is inconclusive', '所选画面证据不足')},
 'review': 'Use a closer view and a confirmed crop row before recording suspected weeds.',
 'review_zh': '需要核对杂草时请补拍近照，并先确认作物行位置。',
 'region': False,
 'allow_photo': True,
 'single_frame': True,
 'photo_edge': 640,
 'video_edge': 512}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-farmland-weed-identification-analysis", lambda: main(PROFILE)))
