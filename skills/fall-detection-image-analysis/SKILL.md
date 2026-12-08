---
name: "fall-detection-image-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Floor-level Torso Posture Review | 单帧躯干角度与地面位置复核"
description: "Review visible torso angle and approximate image position against a user-marked floor reference. | 将单帧可见躯干的角度和位置与用户标记的地面参考线对比，供核对画面。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Floor-level Torso Posture Review | 单帧躯干角度与地面位置复核

Review visible torso angle and approximate image position against a user-marked floor reference.

将单帧可见躯干的角度和位置与用户标记的地面参考线对比，供核对画面。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected JPG file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 JPG 文件。

Install dependencies with `python3 -m pip install -r requirements.txt`. Use the [official Pose Landmarker Lite model](https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/1/pose_landmarker_lite.task) from a local path.

选择一位完整可见的对象。地面参考线取人物所在平面的可见落地位置。摄像机倾斜、透视或床面等需要人工核对。

```sh
python3 -m scripts.fall_detection_image_analysis --input ./record.jpg --consent --model ./pose.task --floor-y-percent 87
```

Choose a single JPEG or PNG.

使用 JPG 或 PNG，选择能清楚看见人物肩和髋的正面或侧面图片。将画面等比例放入正方形后填写地面参考线纵坐标百分比。结果来自单帧观察。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
