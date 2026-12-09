---
name: "smyx-separation-anxiety-relief-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Departure and return interval comparison | 离开与返回活动记录对比"
description: "Compare annotated activity shares before departure and after return, together with observed coverage in both windows. | 按离开前和返回后汇总标注活动占比和观测覆盖时长。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Departure and return interval comparison | 离开与返回活动记录对比

Compare annotated activity shares before departure and after return, together with observed coverage in both windows.

按离开前和返回后汇总标注活动占比和观测覆盖时长。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_separation_anxiety_relief_analysis --input ./record.csv --consent
```

Input uses the CSV columns `start_s,end_s,period,state` in this order.

CSV 表头按顺序填写 `start_s,end_s,period,state`。

Use before_departure and after_return periods and active or quiet states. Record each period at least once. Unlogged seconds are excluded from shares.

请标注时间段来源及可见活动，同一时间段不可重叠。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
