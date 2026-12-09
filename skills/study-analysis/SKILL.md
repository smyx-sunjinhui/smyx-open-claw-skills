---
name: "study-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Reviewed Study Activity Log | 学习活动时长记录复核"
description: "Summarize reading, writing and breaks from reviewed intervals. | 汇总已核对的阅读、书写和休息区间，算出已确认的最长连续学习时间。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Reviewed Study Activity Log | 学习活动时长记录复核

Summarize reading, writing and breaks from reviewed intervals.

汇总已核对的阅读、书写和休息区间，算出已确认的最长连续学习时间。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.study_analysis --input ./record.csv --consent
```

Input uses the CSV columns `start_s,end_s,state` in this order.

CSV 表头按顺序填写 `start_s,end_s,state`。

状态为 reading、writing、break 或 unobserved。只依据使用者已确认的时段。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
