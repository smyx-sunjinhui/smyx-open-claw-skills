---
name: "smyx-pregnant-posture-fatigue-detection-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Posture duration and movement review | 体位时长与活动复核"
description: "Summarize seated, standing, walking and other recorded intervals, and longest uninterrupted seated and standing intervals. | 汇总坐、站、步行及其他已标注体位与动作，并给出最长连续坐姿和站姿时长。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Posture duration and movement review | 体位时长与活动复核

Summarize seated, standing, walking and other recorded intervals, and longest uninterrupted seated and standing intervals.

汇总坐、站、步行及其他已标注体位与动作，并给出最长连续坐姿和站姿时长。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_pregnant_posture_fatigue_detection_analysis --input ./record.csv --consent
```

Input uses the CSV columns `start_s,end_s,state` in this order.

CSV 表头按顺序填写 `start_s,end_s,state`。

Use seated, standing, walking and other. Fill only observed intervals. Treat the result as an activity record.

只填可确认的动作记录，用于回看体位时长。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
