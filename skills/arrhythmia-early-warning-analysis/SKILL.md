---
name: "arrhythmia-early-warning-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Beat Interval Annotation Review | 心搏时点间隔复核"
description: "Compute timing summaries from confirmed beat annotations and the recording sample rate. | 用已确认的心搏样点和采样频率复核观测到的间隔。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Beat Interval Annotation Review | 心搏时点间隔复核

Compute timing summaries from confirmed beat annotations and the recording sample rate.

用已确认的心搏样点和采样频率复核观测到的间隔。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.arrhythmia_early_warning_analysis --input ./record.csv --consent --sampling-hz 360 --mark-gap-ms 800
```

Input uses the CSV columns `sample_index` in this order.

CSV 表头按顺序填写 `sample_index`。

Provide strictly increasing integer sample indices and the sampling rate. A selected time gap can be flagged for annotation review.

输入人工或设备已确认的心搏样点，填写原始采样频率和标注核查阈值。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
