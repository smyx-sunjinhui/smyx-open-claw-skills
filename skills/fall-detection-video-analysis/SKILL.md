---
name: "fall-detection-video-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Downward Motion Clip Review | 躯干向下移动的片段复核"
description: "Locate candidate downward movements toward a user-marked floor reference in an approved indoor video clip. | 在经同意的室内片段中标记躯干向地面参考线移动的候选时点。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Downward Motion Clip Review | 躯干向下移动的片段复核

Locate candidate downward movements toward a user-marked floor reference in an approved indoor video clip.

在经同意的室内片段中标记躯干向地面参考线移动的候选时点。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected MP4 file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 MP4 文件。

Install dependencies with `python3 -m pip install -r requirements.txt`. Use the [official Pose Landmarker Lite model](https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/1/pose_landmarker_lite.task) from a local path.

选择一位完整可见的对象。地面参考线取人物所在平面的可见落地位置。摄像机倾斜、透视或床面等需要人工核对。

```sh
python3 -m scripts.fall_detection_video_analysis --input ./record.mp4 --consent --model ./pose.task --floor-y-percent 87
```

Choose a local video clip.

选择固定机位。将画面等比例放入正方形后填写地面参考线纵坐标百分比。分析前 12 秒并给出候选回看时点，遮挡和多人交错会影响结果。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
