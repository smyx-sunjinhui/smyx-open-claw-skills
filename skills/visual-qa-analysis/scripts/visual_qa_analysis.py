"""Visual Question Review for user-selected local media."""

from skills.video_review_runtime.scripts.engine import main

PROFILE = {'title': 'Visual Question Review',
 'task': 'Identify the primary visible subject type.',
 'choices': {'animal': ('Animal visible', '可见动物'),
             'plant': ('Plant visible', '可见植物'),
             'object': ('Object visible', '可见物体'),
             'person': ('Person present', '可见人物'),
             'unclear': ('Not clear from the provided image or frames', '所选画面证据不足')},
 'review': 'Only the supplied frames are included.',
 'review_zh': '结果仅覆盖所选抽样画面。',
 'allow_photo': True,
 'single_frame': True,
 'questions': {'subject': {'task': 'Identify the dominant visible subject type.',
                           'choices': {'animal': ('Animal visible', '可见动物'),
                                       'plant': ('Plant visible', '可见植物'),
                                       'object': ('Object visible', '可见物体'),
                                       'person': ('Person present', '可见人物'),
                                       'unclear': ('Not clear from the provided image or frames',
                                                   '所选画面证据不足')}},
               'setting': {'task': 'Classify clearly visible setting features.',
                           'choices': {'indoor': ('Indoor setting visible', '可见室内环境'),
                                       'outdoor': ('Outdoor setting visible', '可见户外环境'),
                                       'unclear': ('Not clear from the provided image or frames',
                                                   '所选画面证据不足')}},
               'visibility': {'task': 'Assess whether the dominant object is clearly visible, '
                                      'obscured, or blurred.',
                              'choices': {'clear': ('Main subject visible', '主要主体可见'),
                                          'blurred': ('Main subject visibly blurred', '主要主体明显模糊'),
                                          'obscured': ('Main subject partly covered', '主要主体被遮挡'),
                                          'unclear': ('Not clear from the provided image or frames',
                                                      '所选画面证据不足')}}}}

if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("visual-qa-analysis", lambda: main(PROFILE)))
