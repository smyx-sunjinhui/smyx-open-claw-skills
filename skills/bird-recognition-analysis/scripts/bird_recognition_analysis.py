"""Bird Footage Review for a user-selected local video."""

from skills.video_review_runtime.scripts.engine import main

PROFILE = {'title': 'Bird Footage Review',
 'task': 'Look for a clearly visible bird. Select bird_feeding only when reaching for food or '
         'pecking can be seen.',
 'choices': {'bird_feeding': ('Bird visibly feeding or pecking', '可见鸟取食或啄食'),
             'bird_other': ('Bird visible', '可见鸟'),
             'not_visible': ('No bird confirmed in sampled frames', '抽样画面未确认可见鸟'),
             'unclear': ('Unclear in the sampled frames', '抽样画面证据不足')},
 'review': 'Species and continuous behavior need more views or specialist confirmation.',
 'review_zh': '物种和连续行为需更多角度或人工确认。'}

if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("bird-recognition-analysis", lambda: main(PROFILE)))
