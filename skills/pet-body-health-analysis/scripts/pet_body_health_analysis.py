"""Review the selected local media."""

from skills.video_review_runtime.scripts.engine import main


PROFILE = {'title': 'Pet Body View Completeness',
 'task': 'Select side when a visible cat or dog body includes its shoulder, torso and rear '
         'hips. Select partial when a recognizable dog muzzle over a drinking bowl or a '
         'recognizable pet head is visible without an entire body. For example, a cropped '
         'dog nose, white fur and a drinker can be partial. Select no_pet only when the '
         'scene contains no identifiable pet part.',
 'choices': {'side': ('Most of the pet’s torso is visible', '宠物躯干大部可见'),
             'partial': ('Only part of the pet is visible', '仅可见宠物局部'),
             'no_pet': ('No cat or dog confirmed', '未确认猫或犬'),
             'unclear': ('The selected view is inconclusive', '所选画面证据不足')},
 'review': 'For repeat comparisons use the same distance, background and camera height.',
 'review_zh': '持续对比时使用相同距离、背景和拍摄高度。',
 'region': False,
 'allow_photo': True,
 'single_frame': True,
 'photo_edge': 640,
 'video_edge': 512,
 'precheck': {'task': 'Is a pet torso visible from chest toward rear hips? A close-up with '
                      'only a muzzle or front paw at a drinking bowl lacks the torso, and a '
                      'parcel or a room without a pet lacks the torso. Choose usable only '
                      'for a visible pet trunk with shoulder and hip area.',
              'choices': {'usable': ('The required view is present', '具备可用视图'),
                          'out_of_scope': ('The required view is not present', '缺少宠物躯干视图'),
                          'unclear': ('Image evidence is unclear', '画面证据不足')}}}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("pet-body-health-analysis", lambda: main(PROFILE)))
