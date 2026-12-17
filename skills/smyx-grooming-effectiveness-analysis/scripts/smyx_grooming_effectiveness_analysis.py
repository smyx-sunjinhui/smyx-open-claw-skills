"""Review the selected local media."""

from skills.video_review_runtime.scripts.engine import main


PROFILE = {'title': 'Grooming Tool Contact Review',
 'task': "Choose contact only when a grooming brush or comb is visibly touching an animal's "
         "fur. Choose visible_fur if an animal's fur is visible with no clear tool contact. "
         'Choose absent if neither can be seen.',
 'choices': {'contact': ('A grooming tool visibly touches the coat', '可见梳理工具接触宠物毛发'),
             'visible_fur': ('Fur is visible without clear grooming-tool contact',
                             '可见毛发，未见清晰的梳理工具接触'),
             'absent': ('No usable grooming view', '无可用的梳理画面'),
             'unclear': ('The selected view is inconclusive', '所选画面的证据不足')},
 'review': 'Compare before and after views with the same lighting to review grooming '
           'results.',
 'review_zh': '梳理结果可用相同光线下的前后照片对比。',
 'allow_photo': True,
 'single_frame': True,
 'photo_edge': 640,
 'video_edge': 480}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-grooming-effectiveness-analysis", lambda: main(PROFILE)))
