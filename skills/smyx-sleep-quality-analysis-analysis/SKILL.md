---
name: "smyx-sleep-quality-analysis-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Reviewed Pet Resting Intervals | 宠物已核对休息时段汇总"
description: "Summarize explicit rest and activity intervals and their observed coverage. | 汇总已核实的宠物休息和活动时间，并给出未观察范围。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Reviewed Pet Resting Intervals | 宠物已核对休息时段汇总

Summarize explicit rest and activity intervals and their observed coverage.

汇总已核实的宠物休息和活动时间，并给出未观察范围。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_sleep_quality_analysis_analysis --input ./record.csv --consent
```

Input uses the CSV columns `start_s,end_s,state` in this order.

CSV 表头按顺序填写 `start_s,end_s,state`。

状态为 resting、active 或 unobserved。休息占比以可观察总体为分母。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
