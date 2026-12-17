"""Review the selected local media."""

from skills.video_review_runtime.scripts.engine import SAMPLE_SECONDS, main
from skills.video_review_runtime.scripts.measure import decoded_rgb


PROFILE = {'title': 'Root Visibility Through Container',
 'task': 'Find thin, pale root strands below the stem base only. A dark clump of soil held '
         'in a palm with no distinct exposed pale filaments means blocked. Green stems, '
         'petioles and isolated grains of soil never count as root strands. Select roots for '
         'distinct light-colored branching filaments against water, air, or soil.',
 'choices': {'roots': ('Root strands are clearly visible', '画面可见根须'),
             'blocked': ('The root area is hidden or outside the view', '根区被遮挡或超出画面'),
             'unclear': ('The selected view is inconclusive', '所选画面证据不足')},
 'review': 'Check a closer view of the root zone to compare strand color or longer-term '
           'changes.',
 'review_zh': '根须颜色和变化请结合根区近照与后续同角度记录。',
 'region': True,
 'allow_photo': True,
 'single_frame': True,
 'photo_edge': 640,
 'video_edge': 512,
 'precheck': {'task': "Check the area below the stem. A plant held in a person's hand with "
                      'its root area embedded in a dark dirt clump is out_of_scope. A '
                      'transparent glass jar with strands visible below the stem, or an '
                      'exposed pale branching cluster of roots, is usable. Use out_of_scope '
                      'if the view shows only leaves and soil, without a transparent view '
                      'below the stem.',
              'choices': {'usable': ('The required view is present', '具备可用视图'),
                          'out_of_scope': ('The required view is not present', '土块或容器遮住根区'),
                          'unclear': ('Image evidence is unclear', '画面证据不足')}}}


def dark_earth_coverage(encoded):
    with decoded_rgb(encoded) as frame:
        channels = [channel.tobytes() for channel in frame.split()]
        crop_area = frame.width * frame.height
        warm = bright = 0
        for red, green, blue in zip(*channels):
            warm += red > 1.3 * green and green > 1.1 * blue
            bright += min(red, green, blue) > 155
        return warm / crop_area, bright / crop_area


def check_visibility(images):
    measurements = [dark_earth_coverage(image) for image in images]
    if all(warm >= 0.6 and bright < 0.025 for warm, bright in measurements):
        return {"finding": "unclear", "analysis_status": "reviewed",
                "observation": "Warm-colored material dominates the crop and root details are hard to verify",
                "observation_zh": "所选区域以暖色材质为主，难以核实根须细节",
                "frames_sampled": len(images), "sample_interval_seconds": SAMPLE_SECONDS,
                "review": PROFILE["review"], "review_zh": PROFILE["review_zh"]}
    return None


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-root-health-transparent-pot-analysis", lambda: main(PROFILE, view_check=check_visibility)))
