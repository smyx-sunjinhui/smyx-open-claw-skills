---
name: "child-dangerous-behavior-recognition-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Marked area entry review | 标注区域进入复核"
description: "Find sustained entries of visible ankles into a user-marked image area in a fixed-camera recording | 复核固定录像中清楚可见的双脚进入所标画面范围的时点"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Marked area entry review | 标注区域进入复核

Run with Python 3.11 or later from the installation directory after obtaining explicit approval to read the selected files.

从安装目录使用 Python 3.11 或更高版本运行。读取所选文件前，取得用户本次明确同意。

```sh
python3 -m scripts.child_dangerous_behavior_recognition_analysis --input ./clip.mp4 --model ./pose-landmarker.task --region 30,60,60,94 --min-seconds 0.5 --consent
```

Install the bundled requirements and save the [official Pose Landmarker Lite model](https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/1/pose_landmarker_lite.task) on your computer. Choose an authorized MP4, MOV or AVI with one subject, a fixed camera and both ankles visible. Give the rectangle in image percentages (left,top,right,bottom). The first 12 seconds are sampled eight times per second.

安装包内依赖，将上述官方模型下载到本机。选择单人、固定机位、双脚踝可见的授权 MP4、MOV 或 AVI。按左、上、右、下的画面百分比填写画面区域。命令每秒取样 8 次，最多取开头 12 秒。

An entry requires a recent visible outside sample and consecutive samples with both ankles inside. Missing or partial views and footage starting inside are marked separately. Verify the candidate timestamp in the original footage. The output is a review of a drawn image region.

进入事件需要先看到双脚在区外，随后连续看到双脚在区内。无法看清及起始就在区内的片段单列。请按候选时点回看片段。结果用于复核已标注的画面范围。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
