---
name: "smyx-fish-gasping-ammonia-warning-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Fish Surface Activity and Meter Log | 鱼群水面活动与水质仪表记录"
description: "Summarize observed surface events alongside separately measured total ammonia nitrogen, with user-selected review limits. | 分别汇总可见浮头事件和仪表实测氨氮读数，并按用户给定的复核线标记记录。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Fish Surface Activity and Meter Log | 鱼群水面活动与水质仪表记录

Summarize observed surface events alongside separately measured total ammonia nitrogen, with user-selected review limits.

分别汇总可见浮头事件和仪表实测氨氮读数，并按用户给定的复核线标记记录。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_fish_gasping_ammonia_warning_analysis --input ./record.csv --consent --review-mg-l 0.5
```

Input uses the CSV columns `elapsed_s,observed_s,surface_events,ammonia_as_n_mg_l` in this order.

CSV 表头按顺序填写 `elapsed_s,observed_s,surface_events,ammonia_as_n_mg_l`。

同一水槽依时间记录实际观测和以 N 计的氨氮读数。只有仪表读数的行将观察时长和次数两列留空。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
