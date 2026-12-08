---
name: "pet-health-monitoring-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Pet Daily Care Observation Log | 宠物日常照护观察记录"
description: "Compare observed resting, moving, eating and drinking time between two recorded days. | 对比两个观测日的休息、移动、进食、饮水及当日已观察时长。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Pet Daily Care Observation Log | 宠物日常照护观察记录

Compare observed resting, moving, eating and drinking time between two recorded days.

对比两个观测日的休息、移动、进食、饮水及当日已观察时长。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.pet_health_monitoring_analysis --input ./record.csv --consent
```

Input uses the CSV columns `day,start_s,end_s,state` in this order.

CSV 表头按顺序填写 `day,start_s,end_s,state`。

Use day_1 and day_2, each with non-overlapping intervals. State values are rest, move, eat and drink. Compare observed shares so coverage differences remain visible.

两天分别填写时间段，日内时间从当天观测起点算起。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
