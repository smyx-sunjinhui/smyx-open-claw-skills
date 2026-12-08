---
name: "smyx-elderly-long-term-immobility-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Reviewed Still Interval Log | 已核对静止时段汇总"
description: "Total annotated still time and find the longest continuous reviewed still interval. | 汇总已标注静止时间和最长连续静止区间，并给出记录缺口。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Reviewed Still Interval Log | 已核对静止时段汇总

Total annotated still time and find the longest continuous reviewed still interval.

汇总已标注静止时间和最长连续静止区间，并给出记录缺口。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_elderly_long_term_immobility_analysis --input ./record.csv --consent
```

Input uses the CSV columns `start_s,end_s,state` in this order.

CSV 表头按顺序填写 `start_s,end_s,state`。

状态为 moving、still 或 unobserved。时间缺口会中断连续时长。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
