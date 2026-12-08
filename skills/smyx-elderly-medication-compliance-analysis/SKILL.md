---
name: "smyx-elderly-medication-compliance-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Self-confirmed Schedule Log | 用户确认的用药记录核对"
description: "Compare reviewed schedule rows and user-entered confirmations and report missing or late confirmations. | 核对已填写的用药计划行和用户确认时间，列出未确认及较晚确认的记录。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Self-confirmed Schedule Log | 用户确认的用药记录核对

Compare reviewed schedule rows and user-entered confirmations and report missing or late confirmations.

核对已填写的用药计划行和用户确认时间，列出未确认及较晚确认的记录。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_elderly_medication_compliance_analysis --input ./record.csv --consent --review-delay-min 30
```

Input uses the CSV columns `scheduled_at,confirmed_at` in this order.

CSV 表头按顺序填写 `scheduled_at,confirmed_at`。

用带同一时区偏移的 ISO 时间。confirmed_at 为用户确认时间，缺失留空。可指定记录时差复核分钟数。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
