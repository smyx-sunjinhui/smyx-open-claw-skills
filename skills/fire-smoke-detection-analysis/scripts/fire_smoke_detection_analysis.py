"""Smoke and Flame Footage Review for user-selected local media."""

from skills.video_review_runtime.scripts.engine import main

PROFILE = {'title': 'Smoke and Flame Footage Review',
 'task': 'Look only for a distinct outlined bright flame or an airborne plume attached to an '
         'identifiable source. Ordinary reflections, clouds, mist, fur and water bowls are not '
         'evidence. Choose none if no candidate is confirmed.',
 'choices': {'flame': ('Possible visible flame', '有疑似可见火焰线索'),
             'smoke': ('Possible visible smoke plume', '有疑似可见烟羽线索'),
             'both': ('Possible flame and smoke clues', '有疑似烟火线索'),
             'none': ('No flame or smoke confirmed in sampled view', '抽样画面未确认烟火'),
             'unclear': ('Not clear from the provided image or frames', '所选画面证据不足')},
 'review': 'Use original footage and on-site checks for safety decisions.',
 'review_zh': '安全处置需依据现场和原始连续画面。',
 'allow_photo': True}

if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("fire-smoke-detection-analysis", lambda: main(PROFILE)))
