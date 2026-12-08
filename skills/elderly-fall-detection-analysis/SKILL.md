---
name: "elderly-fall-detection-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Floor-Level Posture Sequence Review | 向下移动后的近地体位复核"
description: "Mark a candidate downward torso movement and measure how long a floor-level posture remains visible. | 标记候选躯干向下移动，并测量此后连续可见的近地体位时长。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Floor-Level Posture Sequence Review | 向下移动后的近地体位复核

Mark a candidate downward torso movement and measure how long a floor-level posture remains visible.

标记候选躯干向下移动，并测量此后连续可见的近地体位时长。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected MP4 file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 MP4 文件。

```sh
python3 -m scripts.elderly_fall_detection_analysis --input ./record.mp4 --consent --model ./pose.task --floor-y-percent 70
```

Choose a local video clip.

Install `ffmpeg` and the pinned requirements, and use the [official Pose Landmarker Lite model](https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/1/pose_landmarker_lite.task). Select a stable clip of one fully visible person and provide the ground-line Y percentage in the square letterboxed frame.

由用户安装 ffmpeg 和 requirements.txt 依赖，并将官方模型保存到本机。查看固定机位画面的前 12 秒，标出候选时点及连续可见区间。遮挡、体位变化或片段结束即停止计算。用于回看已经拍摄的片段。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
