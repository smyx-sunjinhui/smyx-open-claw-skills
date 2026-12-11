---
name: "smyx-depression-behavioral-markers-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Daily activity record review | 日常活动时长记录复核"
description: "Compare voluntarily logged daily activity durations and distinguish missing days from recorded zero minutes | 汇总自愿记录的每日活动时长，并区分缺少记录和明确记录零分钟的日期"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Daily activity record review | 日常活动时长记录复核

Compare voluntarily logged daily activity durations and distinguish missing days from recorded zero minutes

汇总自愿记录的每日活动时长，并区分缺少记录和明确记录零分钟的日期

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_depression_behavioral_markers_analysis --input ./record.csv --consent --from-date 2026-12-01 --to-date 2026-12-04
```

Input uses the CSV columns `date,activity,minutes` in this order.

CSV 表头按顺序填写 `date,activity,minutes`。

Enter one activity code from `movement`, `outside`, `social`, `routine`, `recreation` and `other`. Count each time block once and enter whole minutes. Choose up to 31 days. Records outside those dates are excluded. The report contains totals and explicitly missing dates.

每段活动填一个上列类别，用整数分钟记录。活动时段按主类别计一次。选择最多 31 天，输出期间内的活动时长、类别合计及缺少记录的日期。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
