---
name: "smyx-child-separation-anxiety-detection-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Departure and Reunion Observation | 离开与返回观察记录复核"
description: "Pair annotated departures and reunions and measure the first observed activity after a return. | 按时间配对标注的离开与返回，记录返回后首个可见活动的间隔。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Departure and Reunion Observation | 离开与返回观察记录复核

Pair annotated departures and reunions and measure the first observed activity after a return.

按时间配对标注的离开与返回，记录返回后首个可见活动的间隔。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_child_separation_anxiety_detection_analysis --input ./record.csv --consent
```

Input uses the CSV columns `time_s,event` in this order.

CSV 表头按顺序填写 `time_s,event`。

Use departure, return and resumed_activity. Resumed activity means an observable activity confirmed by the person preparing the log. Missing returns and activities have separate results.

用人工确认的事件时点，未观察到返回或后续活动时记录为缺项。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
