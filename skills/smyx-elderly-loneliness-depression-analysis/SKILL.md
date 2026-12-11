---
name: "smyx-elderly-loneliness-depression-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Companion check-in schedule review | 陪伴联系日程复核"
description: "Compare planned companion check-in windows with voluntarily logged contact timestamps | 将事先约定的陪伴联系时间窗与自愿记录的实际联系时间进行核对"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Companion check-in schedule review | 陪伴联系日程复核

Compare planned companion check-in windows with voluntarily logged contact timestamps

将事先约定的陪伴联系时间窗与自愿记录的实际联系时间进行核对

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_elderly_loneliness_depression_analysis --input ./record.csv --consent --as-of 2026-12-04T12:00+08:00
```

Input uses the CSV columns `window_start,window_end,contact_at` in this order.

CSV 表头按顺序填写 `window_start,window_end,contact_at`。

Use ISO timestamps with explicit timezone offsets. Enter one planned window per row in chronological order. Assign a recorded contact only once and leave the field blank when the record is unavailable. Supply the review cutoff with `--as-of`. Results show contact within the planned window, outside it, still unrecorded, or upcoming.

按时间顺序为每次预约填写起止时间，均使用含时区的 ISO 时间。把实际记录时间填入 contact_at，缺记录则留空。每次联系只填一行。用 --as-of 给出核对截止时点。输出区分按约联系、时段外联系、待补记录和未到期。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
