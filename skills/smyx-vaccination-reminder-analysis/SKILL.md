---
name: "smyx-vaccination-reminder-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Recorded Care Appointment Reminder | 已确认照护预约提醒"
description: "Organize user-entered care appointments by upcoming and past-due dates. | 把用户已确认的照护预约按即将到期和已过期整理。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Recorded Care Appointment Reminder | 已确认照护预约提醒

Organize user-entered care appointments by upcoming and past-due dates.

把用户已确认的照护预约按即将到期和已过期整理。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_vaccination_reminder_analysis --input ./record.csv --consent --as-of 2026-12-08 --days-ahead 30
```

Input uses the CSV columns `appointment,due_on,status` in this order.

CSV 表头按顺序填写 `appointment,due_on,status`。

日期为 YYYY-MM-DD，状态填 scheduled、completed 或 cancelled。只录入用户已经确认的预约。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
