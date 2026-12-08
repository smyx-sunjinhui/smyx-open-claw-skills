---
name: "smyx-public-place-group-emotion-index-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Venue Occupancy Review | 公共区域在场人数复核"
description: "Summarize anonymous venue counts and report observed periods at or above a selected occupancy threshold. | 汇总公共区域匿名人数，给出达到所选人数值的观测时段。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Venue Occupancy Review | 公共区域在场人数复核

Summarize anonymous venue counts and report observed periods at or above a selected occupancy threshold.

汇总公共区域匿名人数，给出达到所选人数值的观测时段。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_public_place_group_emotion_index_analysis --input ./record.csv --consent --headcount-threshold 12
```

Input uses the CSV columns `start_s,end_s,headcount` in this order.

CSV 表头按顺序填写 `start_s,end_s,headcount`。

Use a single zone and a consistent counting rule. Set the threshold for the zone. Gaps count as unobserved time.

只填区域合计，填入自选人数值。同一记录使用统一计数口径。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
