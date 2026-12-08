---
name: "smyx-classroom-engagement-analysis-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Classroom group activity log | 课堂小组活动统计"
description: "Summarize attendance and visible group participation marks from anonymized interval counts. | 用匿名分段人数记录汇总课堂可观测的小组参与标注。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Classroom group activity log | 课堂小组活动统计

Summarize attendance and visible group participation marks from anonymized interval counts.

用匿名分段人数记录汇总课堂可观测的小组参与标注。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_classroom_engagement_analysis_analysis --input ./record.csv --consent
```

Input uses the CSV columns `start_s,end_s,present_count,participating_count` in this order.

CSV 表头按顺序填写 `start_s,end_s,present_count,participating_count`。

Count visible responses or assigned group actions using a consistent rule. No names or individual scores are needed.

按统一的可见动作口径填写在场和参与人数。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
