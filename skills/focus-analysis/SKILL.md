---
name: "focus-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Task Session Continuity Review | 任务时段与中断复核"
description: "Summarize task continuity and time away from a task using an approved interval log. | 按标注记录统计连续任务时段、中断以及回到任务的时间。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Task Session Continuity Review | 任务时段与中断复核

Summarize task continuity and time away from a task using an approved interval log.

按标注记录统计连续任务时段、中断以及回到任务的时间。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.focus_analysis --input ./record.csv --consent
```

Input uses the CSV columns `start_s,end_s,state` in this order.

CSV 表头按顺序填写 `start_s,end_s,state`。

Use task, interruption or break. A return is recorded only across adjoining interruption and task intervals. Times without a recorded state remain uncovered.

填写已确认的任务、中断或休息区间，空档单独列出。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
