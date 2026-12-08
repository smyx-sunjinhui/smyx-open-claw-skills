---
name: "smyx-elderly-night-bed-exit-wandering-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Reviewed Night Bed Exit Intervals | 夜间离床区间与确认次数复核"
description: "Review manually annotated bed-exit intervals and count departures with visible transitions. | 汇总已标注的离床区间，区分已核对的离床动作与仅有床外记录的情况。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Reviewed Night Bed Exit Intervals | 夜间离床区间与确认次数复核

Review manually annotated bed-exit intervals and count departures with visible transitions.

汇总已标注的离床区间，区分已核对的离床动作与仅有床外记录的情况。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_elderly_night_bed_exit_wandering_analysis --input ./record.csv --consent
```

Input uses the CSV columns `start_s,end_s,state` in this order.

CSV 表头按顺序填写 `start_s,end_s,state`。

状态为 in_bed、out_of_bed 或 unobserved。只把连续由床内转为床外的区间计为确认离床。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
