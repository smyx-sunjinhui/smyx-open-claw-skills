"""Plant Morphology Review for user-selected local media."""

from skills.video_review_runtime.scripts.engine import main

PROFILE = {'title': 'Plant Morphology Review',
 'task': 'Inspect the plant itself. Select a visible feature: open flowers first, attached fruits '
         'next, distinctly visible leaves next, or woody branches last. Use unclear if no plant '
         'feature is distinct. You are describing shape, not identifying the species.',
 'choices': {'flower': ('Flower visibly present', '可见花朵'),
             'fruit': ('Fruit visibly attached to a plant', '可见植株上的果实'),
             'leaves': ('Leaf blades visibly present', '可见叶片'),
             'branches': ('Woody branches visibly present', '可见木质枝条'),
             'unclear': ('Not clear from the provided image or frames', '所选画面证据不足')},
 'review': 'Species confirmation needs a regional guide and additional views.',
 'review_zh': '物种确认需结合地区和更多角度。',
 'allow_photo': True,
 'single_frame': True,
 'photo_edge': 640}

if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("plant-species-recognition-analysis", lambda: main(PROFILE)))
