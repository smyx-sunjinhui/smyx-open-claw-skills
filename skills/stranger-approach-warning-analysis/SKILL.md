---
name: "stranger-approach-warning-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Boundary approach log | 区域接近记录复核"
description: "Find marked approaches that reach a user-selected distance or enter the area, from an anonymous nearest-distance log. | 在不含身份信息的最近距离记录中查找达到阈值或进入区域的时间。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Boundary approach log | 区域接近记录复核

Find marked approaches that reach a user-selected distance or enter the area, from an anonymous nearest-distance log.

在不含身份信息的最近距离记录中查找达到阈值或进入区域的时间。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.stranger_approach_warning_analysis --input ./record.csv --consent
```

Input uses the CSV columns `time_s,distance_m` in this order.

CSV 表头按顺序填写 `time_s,distance_m`。

Distance is zero at the boundary and negative inside. Supply strictly increasing timestamps and select the reporting threshold in metres.

边界为零，区域内为负。可在命令末尾用 --threshold-m 指定米数，默认 1 米。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
