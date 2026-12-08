---
name: "smyx-driver-head-pose-abnormality-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Recorded Head Direction Review | 驾驶画面头部方向记录复核"
description: "Review annotated yaw and pitch intervals against camera-calibrated user thresholds. | 按相机标定方向和用户给定的角度范围，复核已标注的头部方向和时长。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Recorded Head Direction Review | 驾驶画面头部方向记录复核

Review annotated yaw and pitch intervals against camera-calibrated user thresholds.

按相机标定方向和用户给定的角度范围，复核已标注的头部方向和时长。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_driver_head_pose_abnormality_analysis --input ./record.csv --consent --yaw-review-deg 25 --down-review-deg 20
```

Input uses the CSV columns `start_s,end_s,yaw_deg,down_deg` in this order.

CSV 表头按顺序填写 `start_s,end_s,yaw_deg,down_deg`。

每行记录一个姿态稳定区间，yaw_deg 为左右角度，down_deg 向下为正。报告超出所设角度的观察时长。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
