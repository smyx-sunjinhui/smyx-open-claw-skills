---
name: "smyx-elderly-loneliness-comfort-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Recorded Caregiver Visit Review | 照护陪伴记录汇总"
description: "Summarize user-confirmed in-person and remote visits with their durations. | 汇总用户确认的到访及远程联系次数和时长。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Recorded Caregiver Visit Review | 照护陪伴记录汇总

Summarize user-confirmed in-person and remote visits with their durations.

汇总用户确认的到访及远程联系次数和时长。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_elderly_loneliness_comfort_analysis --input ./record.csv --consent
```

Input uses the CSV columns `date,duration_min,type` in this order.

CSV 表头按顺序填写 `date,duration_min,type`。

type 填 in_person 或 remote。每行记录一个已完成的联系事件。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
