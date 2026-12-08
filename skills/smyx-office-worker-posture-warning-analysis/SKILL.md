---
name: "smyx-office-worker-posture-warning-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Desk Posture Interval Review | 办公坐姿与起身时段复核"
description: "Summarize reviewed seated, standing and movement intervals and identify uninterrupted seated bouts. | 从已核对的坐姿、站姿和移动区间计算时长，并标记连续坐姿时段。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Desk Posture Interval Review | 办公坐姿与起身时段复核

Summarize reviewed seated, standing and movement intervals and identify uninterrupted seated bouts.

从已核对的坐姿、站姿和移动区间计算时长，并标记连续坐姿时段。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_office_worker_posture_warning_analysis --input ./record.csv --consent --review-minutes 30
```

Input uses the CSV columns `start_s,end_s,state` in this order.

CSV 表头按顺序填写 `start_s,end_s,state`。

state 填 seated、standing、moving 或 unobserved。缺失时段和未观察区间均打断连续坐姿。可填写自定复核时长。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
