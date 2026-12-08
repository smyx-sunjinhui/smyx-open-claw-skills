---
name: "smyx-child-poor-posture-detection-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Seated Torso Angle Review | 已选坐姿区间躯干倾角复核"
description: "Mark visible torso lean in a user-confirmed seated window of a fixed-camera clip. | 在用户选定的坐姿片段中找出超过自设倾角的可见帧。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Seated Torso Angle Review | 已选坐姿区间躯干倾角复核

Mark visible torso lean in a user-confirmed seated window of a fixed-camera clip.

在用户选定的坐姿片段中找出超过自设倾角的可见帧。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected MP4 file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 MP4 文件。

```sh
python3 -m scripts.smyx_child_poor_posture_detection_analysis --input ./record.mp4 --consent --model ./pose.task --start-s 0 --end-s 1.25 --min-lean-deg 20
```

Choose a local video clip.

Install ffmpeg and dependencies from requirements.txt. Supply the [official local Pose Landmarker Lite model](https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/1/pose_landmarker_lite.task). Choose the time range from the first 12 seconds and a lean threshold relative to the image vertical.

选定固定机位中已确认的坐姿时段和相对画面垂直线的阈值。遮挡时只统计能辨认的躯干帧。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
