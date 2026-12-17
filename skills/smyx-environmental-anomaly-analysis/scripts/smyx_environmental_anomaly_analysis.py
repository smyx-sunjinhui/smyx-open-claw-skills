"""Review the selected local media."""

from skills.video_review_runtime.scripts.engine import main


PROFILE = {'title': 'Outdoor Plume View Review',
 'task': 'Choose plume only when a localized narrow source and a distinct elongated or '
         'fan-shaped band extending away from it are both visible. Uniform marine cloud '
         'cells, isolated clouds, foliage, ground objects, timestamps and light spots are '
         'not plumes. If a plume-like band has no distinguishable localized source, choose '
         'unclear. If nothing plume-like is visible, choose absent.',
 'choices': {'plume': ('A localized plume-like shape is visible', '可见从局部向外延伸的羽流状区域'),
             'absent': ('No distinct plume confirmed', '未确认羽流形态'),
             'unclear': ('The selected view is inconclusive', '所选画面证据不足')},
 'review': 'Use independent location, time, and environmental observations to establish the '
           'material or source.',
 'review_zh': '羽流材质与来源需结合地点、时间和其他现场观测。',
 'region': False,
 'allow_photo': True,
 'single_frame': True,
 'photo_edge': 640,
 'video_edge': 512,
 'precheck': {'task': 'Decide whether this is a remote aerial photograph or satellite '
                      'imagery of a wide landscape, ocean or weather systems. A close-up of '
                      'plants, fruit, leaves or a garden object is out_of_scope. Choose '
                      'usable only for a clearly wide overhead environmental view.',
              'choices': {'usable': ('The required view is present', '具备可用视图'),
                          'out_of_scope': ('The required view is not present', '缺少航空或卫星视角'),
                          'unclear': ('Image evidence is unclear', '画面证据不足')}}}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-environmental-anomaly-analysis", lambda: main(PROFILE)))
