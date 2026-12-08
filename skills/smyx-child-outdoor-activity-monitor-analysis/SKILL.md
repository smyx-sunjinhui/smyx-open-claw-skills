---
name: "smyx-child-outdoor-activity-monitor-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Reviewed Outdoor Activity Log | 儿童户外活动记录时长汇总"
description: "Total outdoor active and stationary time from caregiver-reviewed intervals. | 汇总照护者已核对的户外活动、停留时长和记录缺口。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Reviewed Outdoor Activity Log | 儿童户外活动记录时长汇总

Total outdoor active and stationary time from caregiver-reviewed intervals.

汇总照护者已核对的户外活动、停留时长和记录缺口。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_child_outdoor_activity_monitor_analysis --input ./record.csv --consent
```

Input uses the CSV columns `start_s,end_s,state` in this order.

CSV 表头按顺序填写 `start_s,end_s,state`。

状态为 outdoor_active、outdoor_stationary、indoors 或 unobserved。仅填写已核对的记录区间。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
