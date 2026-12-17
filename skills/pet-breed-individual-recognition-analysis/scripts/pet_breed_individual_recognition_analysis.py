"""Pet Coat Pattern Review for user-selected local media."""

from skills.video_review_runtime.scripts.engine import main

PROFILE = {'title': 'Pet Coat Pattern Review',
 'task': 'Classify the coat as mostly solid, striped, spotted, or two-tone. Avoid guesses about breed '
         'or individual identity.',
 'choices': {'solid': ('Mostly solid coat visible', '可见以单色为主的被毛'),
             'striped': ('Striped coat visible', '可见条纹被毛'),
             'spotted': ('Spotted coat visible', '可见斑点被毛'),
             'two_tone': ('Multiple coat colors visible', '可见多种被毛颜色'),
             'unclear': ('Not clear from the provided image or frames', '所选画面证据不足')},
 'review': 'Use records or a qualified reviewer to confirm breed and identity.',
 'review_zh': '品种和个体归属请用来源记录或人工核对。',
 'allow_photo': True,
 'single_frame': True}

if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("pet-breed-individual-recognition-analysis", lambda: main(PROFILE)))
