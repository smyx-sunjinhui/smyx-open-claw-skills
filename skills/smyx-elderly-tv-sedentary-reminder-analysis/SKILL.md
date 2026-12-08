---
name: "smyx-elderly-tv-sedentary-reminder-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Reviewed TV Viewing and Seating Log | 电视观看与连续坐姿时间复核"
description: "Summarize logged viewing time and the longest continuous seated viewing interval. | 汇总已核对的观看时间与最长连续坐姿观看区间。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Reviewed TV Viewing and Seating Log | 电视观看与连续坐姿时间复核

Summarize logged viewing time and the longest continuous seated viewing interval.

汇总已核对的观看时间与最长连续坐姿观看区间。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_elderly_tv_sedentary_reminder_analysis --input ./record.csv --consent
```

Input uses the CSV columns `start_s,end_s,state` in this order.

CSV 表头按顺序填写 `start_s,end_s,state`。

状态为 seated_viewing、viewing_upright、not_viewing 或 unobserved。连续时长以已覆盖区间计算。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
