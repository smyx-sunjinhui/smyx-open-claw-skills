---
name: "smyx-child-window-climbing-detection-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Marked-ledge upward movement review | 窗沿或台沿附近上移动作复核"
description: "Locate visible upward hip and ankle movement with a wrist near a user-marked ledge | 在用户标记窗沿或台沿的短片中定位手腕靠近、髋部和脚踝同步上移的候选时点"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Marked-ledge upward movement review | 窗沿或台沿附近上移动作复核

Locate visible upward hip and ankle movement with a wrist near a user-marked ledge

在用户标记窗沿或台沿的短片中定位手腕靠近、髋部和脚踝同步上移的候选时点

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected MP4 file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 MP4 文件。

```sh
python3 -m scripts.smyx_child_window_climbing_detection_analysis --input ./record.mp4 --consent --model ./pose_landmarker_lite.task --region 39,12,58,59
```

Choose a local video clip.

Use a fixed camera view with one person and the entire marked edge visible. Mark a narrow region around the sill or ledge in image percentages. Coordinates are left, top, right, bottom. The tool samples up to 12 seconds at eight frames per second and reports a candidate timestamp with measured shifts relative to the image. Inspect the original frame to confirm physical contact. Use `python3 -m pip install -r requirements.txt` and prepare the [Pose Landmarker Lite model](https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/1/pose_landmarker_lite.task), SHA-256 `59929e1d1ee95287735ddd833b19cf4ac46d29bc7afddbbf6753c459690d574a`.

使用固定镜头，让单人及窗沿或台沿同时清晰入镜。按左、上、右、下百分比框选沿口附近区域。工具检查前 12 秒，每秒最多 8 帧，返回手腕靠近且髋部和脚踝上移的时刻，同时记录画面位移。请回看原片核实实际接触。此功能用于选段后人工回看。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
