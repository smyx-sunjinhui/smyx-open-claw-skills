"""Reptile Shedding View for user-selected local media."""

from skills.video_review_runtime.scripts.engine import main

PROFILE = {'title': 'Reptile Shedding View',
 'task': 'Look for a clear loose layer of skin attached to the reptile or a separate shed on the '
         'ground. Do not infer underlying health.',
 'choices': {'partly_detached': ('Partly detached surface skin visible', '可见部分脱离的表皮'),
             'shed_visible': ('Detached shed skin visible', '可见已脱落的蜕皮'),
             'no_clear_shed': ('No clear shed visible', '没有确认可见蜕皮'),
             'unclear': ('Not clear from the provided image or frames', '所选画面证据不足')},
 'review': 'Compare more angles and dated observations for progress.',
 'review_zh': '蜕皮进度需结合更多角度和连续记录。',
 'allow_photo': True,
 'single_frame': True}

if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-reptile-shedding-progress-analysis", lambda: main(PROFILE)))
