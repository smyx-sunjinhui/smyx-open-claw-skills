---
name: "smyx-workplace-stress-heatmap-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Aggregated Workplace Occupancy Grid | 工作场所匿名区域占用网格"
description: "Build an aggregate occupancy grid from summed anonymous counts and the number of observations. | 根据不含身份的区域人数总和与抽样次数，形成区域平均占用网格。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Aggregated Workplace Occupancy Grid | 工作场所匿名区域占用网格

Build an aggregate occupancy grid from summed anonymous counts and the number of observations.

根据不含身份的区域人数总和与抽样次数，形成区域平均占用网格。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_workplace_stress_heatmap_analysis --input ./record.csv --consent
```

Input uses the CSV columns `row,column,observed_people,sample_count` in this order.

CSV 表头按顺序填写 `row,column,observed_people,sample_count`。

行列从零起，observed_people 是该格各次抽样人数之和。没有抽样的格显示为空。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
