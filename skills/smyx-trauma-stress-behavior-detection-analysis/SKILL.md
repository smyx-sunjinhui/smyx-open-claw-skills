---
name: "smyx-trauma-stress-behavior-detection-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Evacuation drill timeline review | 疏散演练时间线复核"
description: "Report manually marked visible milestones from an authorized evacuation drill recording | 汇总授权疏散演练录像中人工标注的可见阶段和时间"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Evacuation drill timeline review | 疏散演练时间线复核

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected annotation file.

从安装目录使用 Python 3.11 或更高版本运行。读取标注文件前取得用户本次明确同意。

```sh
python3 -m scripts.smyx_trauma_stress_behavior_detection_analysis --input ./drill.csv --clip-seconds 60 --consent
```

Use a CSV with columns `phase,time_s`. Record the first visible occurrence for each phase in chronological order.

CSV 表头为 `phase,time_s`。逐段观看授权录像，按时间顺序标注各阶段第一次清楚出现的时间。

- `movement_started` marks the start of visible directed movement | 开始有序移动。
- `exit_seen` marks the first passage through the specified exit | 首次通过预先指定的出口。
- `assembly_seen` marks the first arrival at the specified assembly area | 首次到达预先指定的集合区。
- `end_seen` marks the visible conclusion of the drill | 可见的演练结束。

Use one camera or one continuous edit with a consistent clock. Skip stages outside the frame or clip. The output preserves absent labels as unrecorded and reports elapsed time between marked stages for playback review.

在同一机位或时间连续的录像中复核。镜头或片段外的阶段留空。结果保留未标注状态，并计算已标注阶段之间的时间，便于回看演练录像。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
