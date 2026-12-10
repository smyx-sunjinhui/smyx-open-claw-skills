---
name: "smyx-facial-hrv-trend-monitoring-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Beat interval variability timeline | 心搏间期变异时间线"
description: "Summarize reviewed beat intervals as time-window SDNN and RMSSD with continuity counts. | 按时间窗汇总已复核的心搏间期变异，并显示连续间期数量。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Beat interval variability timeline | 心搏间期变异时间线

Summarize reviewed beat intervals as time-window SDNN and RMSSD with continuity counts.

按时间窗汇总已复核的心搏间期变异，并显示连续间期数量。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_facial_hrv_trend_monitoring_analysis --input ./record.csv --consent --window-s 60
```

Input uses the CSV columns `time_s,interval_ms` in this order.

CSV 表头按顺序填写 `time_s,interval_ms`。

Supply reviewed normal beat intervals and the ending time of each interval. Record time in seconds and intervals in milliseconds. The report describes recorded interval variability as data quality and trend evidence. CSV 使用已复核的正常间期及该间期终点，秒和毫秒需分别填写。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
