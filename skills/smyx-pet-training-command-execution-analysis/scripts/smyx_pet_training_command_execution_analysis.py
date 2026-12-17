"""Review the selected local media."""

from skills.video_review_runtime.scripts.engine import main


PROFILE = {'title': 'Dog Training Pose Review',
 'task': 'Study the orientation of the front legs first. If both forelegs extend forward '
         'roughly along the ground and the chest is low, select lying regardless of the '
         'angle of the head. If the forelegs are near vertical and the rear hips rest on the '
         'ground, select sitting. If rear and front legs bear weight and lift the torso, '
         'select standing. If the surface or rear hips are obstructed and the front-leg '
         'orientation is unclear, select unclear.',
 'choices': {'sitting': ('Hindquarters down and front legs upright', '可见后躯落地、前腿直立的坐姿'),
             'lying': ('Chest lowered and forelegs extended along the surface',
                       '可见胸部降低、前腿沿地面伸展的卧姿'),
             'standing': ('Visible weight-bearing legs support a raised torso',
                          '可见腿部支撑躯干的站姿'),
             'unclear': ('The selected view is inconclusive', '所选画面证据不足')},
 'review': 'Compare with the trainer’s cue time. An isolated frame cannot determine how long '
           'the posture was held.',
 'review_zh': '对照训练记录中的指令时点，保持时长需结合连续画面。',
 'region': False,
 'allow_photo': True,
 'single_frame': True,
 'photo_edge': 640,
 'video_edge': 512,
 'precheck': {'task': 'Is the dog’s chest, ground and at least the visible stretch of a '
                      'foreleg from chest down to its paw clear? A photograph of a dog with '
                      'both forelegs visibly reaching the ground and its rear thighs at the '
                      'side is usable. A close-up of a face at a bowl showing at most one '
                      'detached paw, but no chest and no connected forelegs, is '
                      'out_of_scope.',
              'choices': {'usable': ('The required view is present', '具备可用视图'),
                          'out_of_scope': ('The required view is not present', '缺少胸部与前腿接地视图'),
                          'unclear': ('Image evidence is unclear', '画面证据不足')}}}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-pet-training-command-execution-analysis", lambda: main(PROFILE)))
