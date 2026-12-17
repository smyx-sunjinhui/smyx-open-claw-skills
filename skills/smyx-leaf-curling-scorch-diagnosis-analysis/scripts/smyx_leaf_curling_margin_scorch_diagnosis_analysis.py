"""Leaf Edge Appearance Review for user-selected local media."""

from skills.video_review_runtime.scripts.engine import main

PROFILE = {'title': 'Leaf Edge Appearance Review',
 'task': 'Review the leaf edge only. Identify a visibly dry brown edge or visibly curled edge; require '
         'clear close-up evidence.',
 'choices': {'dry_edge': ('Dry brown leaf margin visible', '可见叶缘干枯变色'),
             'curl': ('Curled leaf margin visible', '可见叶缘卷曲'),
             'unconfirmed': ('No clear edge feature identified', '未确认叶缘异常外观'),
             'unclear': ('Not clear from the provided image or frames', '所选画面证据不足')},
 'review': 'Cause and treatment require growing conditions and professional assessment.',
 'review_zh': '形成原因需结合栽培条件另行核对。',
 'allow_photo': True,
 'single_frame': True}

if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-leaf-curling-scorch-diagnosis-analysis", lambda: main(PROFILE)))
