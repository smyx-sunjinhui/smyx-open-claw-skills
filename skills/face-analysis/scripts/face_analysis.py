"""Review the selected local media."""

from skills.video_review_runtime.scripts.engine import main


PROFILE = {'title': 'Face View Clarity Review',
 'task': 'Review only whether facial features are visible. Choose clear when a real human '
         'face is present and its eyes, nose and mouth are all clear. Choose partial if a '
         'face is visible but at least one key feature is obscured or out of frame. Choose '
         'no_face if there is no human face or only a featureless mannequin head. Do not '
         'identify anyone or infer health or emotion.',
 'choices': {'clear': ('The face and its main features are visible', '面部和主要部位清晰可见'),
             'partial': ('Some facial features are obscured or out of frame',
                         '部分面部区域被遮挡或超出画面'),
             'no_face': ('No clearly visible human face', '未见清晰可见的人脸'),
             'unclear': ('The selected view is inconclusive', '所选画面的证据不足')},
 'review': 'Adjust exposure or framing if necessary and ask consent before using another '
           'image.',
 'review_zh': '需要换片时先取得同意。光线或取景影响可见性时，可调整后重新拍摄。',
 'allow_photo': True,
 'single_frame': True,
 'photo_edge': 640,
 'video_edge': 480}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("face-analysis", lambda: main(PROFILE)))
