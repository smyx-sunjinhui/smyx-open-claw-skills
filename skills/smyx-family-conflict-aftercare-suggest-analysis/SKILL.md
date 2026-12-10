---
name: "smyx-family-conflict-aftercare-suggest-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Discussion Follow-up Log | 家庭沟通事项与后续复盘"
description: "Organize explicitly marked discussion topics by agreement and follow-up status. | 按手工记录的沟通事项汇总确认状态和待跟进项。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Discussion Follow-up Log | 家庭沟通事项与后续复盘

Organize explicitly marked discussion topics by agreement and follow-up status.

按手工记录的沟通事项汇总确认状态和待跟进项。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_family_conflict_aftercare_suggest_analysis --input ./record.csv --consent
```

Input uses the CSV columns `time_s,topic,event` in this order.

CSV 表头按顺序填写 `time_s,topic,event`。

Use topic short labels without names. Mark raised, acknowledged, agreed or reopened. A concluded item can be reopened for follow-up.

只填写参与者确认的事件，话题用简短代号。输出待跟进清单和每项最后记录。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
