---
name: "smyx-rehab-motivation-encouragement-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Self-Selected Practice Log Review | 自定练习时长与进度记录"
description: "Compare completed practice minutes with a user-entered goal across selected days. | 按日期对比用户登记的练习分钟数和自行设定的目标，汇总实际完成时间。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Self-Selected Practice Log Review | 自定练习时长与进度记录

Compare completed practice minutes with a user-entered goal across selected days.

按日期对比用户登记的练习分钟数和自行设定的目标，汇总实际完成时间。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_rehab_motivation_encouragement_analysis --input ./record.csv --consent
```

Input uses the CSV columns `date,practiced_min,target_min` in this order.

CSV 表头按顺序填写 `date,practiced_min,target_min`。

每天只填一行，使用真实练习时长和事先选择的目标。仅汇总记录与目标差额。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
