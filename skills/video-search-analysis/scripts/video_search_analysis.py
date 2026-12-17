"""Clip Subject Search for user-selected local media."""

from skills.video_review_runtime.scripts.engine import main

PROFILE = {'title': 'Clip Subject Search',
 'task': 'Look for the selected subject in this frame.',
 'choices': {'match': ('Requested subject visible in this sample', '本次抽样可见所选主体'),
             'absent': ('Requested subject not confirmed', '本次抽样未确认所选主体'),
             'unclear': ('Not clear from the provided image or frames', '所选画面证据不足')},
 'review': 'Read the returned window offsets and review the original clip. The start is a nominal '
           'sampling offset.',
 'review_zh': '根据返回的窗口起点回看原片，起点为抽样偏移。',
 'analysis': 'search',
 'questions': {'animal': {'task': 'Find a visible animal such as a dog, bird, cat or fish in this '
                                  'image. Mark match only if it is clearly visible. Choose absent if '
                                  'the selected subject is not visible.',
                          'choices': {'match': ('Requested subject visible in this sample',
                                                '本次抽样可见所选主体'),
                                      'absent': ('Requested subject not confirmed', '本次抽样未确认所选主体'),
                                      'unclear': ('Not clear from the provided image or frames',
                                                  '所选画面证据不足')}},
               'plant': {'task': 'Find a visible living plant or a fruit attached to a plant in this '
                                 'image. Mark match only if it is clearly visible. Choose absent if '
                                 'the selected subject is not visible.',
                         'choices': {'match': ('Requested subject visible in this sample',
                                               '本次抽样可见所选主体'),
                                     'absent': ('Requested subject not confirmed', '本次抽样未确认所选主体'),
                                     'unclear': ('Not clear from the provided image or frames',
                                                 '所选画面证据不足')}},
               'person': {'task': 'Find a visible person or distinctly human-shaped figure in this '
                                  'image. Mark match only if it is clearly visible. Choose absent if '
                                  'the selected subject is not visible.',
                          'choices': {'match': ('Requested subject visible in this sample',
                                                '本次抽样可见所选主体'),
                                      'absent': ('Requested subject not confirmed', '本次抽样未确认所选主体'),
                                      'unclear': ('Not clear from the provided image or frames',
                                                  '所选画面证据不足')}},
               'vehicle': {'task': 'Find a visible vehicle including bicycles in this image. Mark '
                                   'match only if it is clearly visible. Choose absent if the selected '
                                   'subject is not visible.',
                           'choices': {'match': ('Requested subject visible in this sample',
                                                 '本次抽样可见所选主体'),
                                       'absent': ('Requested subject not confirmed', '本次抽样未确认所选主体'),
                                       'unclear': ('Not clear from the provided image or frames',
                                                   '所选画面证据不足')}}}}

if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("video-search-analysis", lambda: main(PROFILE)))
