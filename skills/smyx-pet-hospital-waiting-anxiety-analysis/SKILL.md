---
name: "smyx-pet-hospital-waiting-anxiety-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Pet waiting-room activity log | 宠物等候区活动统计"
description: "Summarize marked resting, moving and handling, including the longest observed moving interval. | 统计等候区标注的休息、移动及被安抚或移抱的时长。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Pet waiting-room activity log | 宠物等候区活动统计

Summarize marked resting, moving and handling, including the longest observed moving interval.

统计等候区标注的休息、移动及被安抚或移抱的时长。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_pet_hospital_waiting_anxiety_analysis --input ./record.csv --consent
```

Input uses the CSV columns `start_s,end_s,state` in this order.

CSV 表头按顺序填写 `start_s,end_s,state`。

State values are rest, move and handling. Gaps break a moving streak and are reported separately.

由观察员标注状态。空档单独列出。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
