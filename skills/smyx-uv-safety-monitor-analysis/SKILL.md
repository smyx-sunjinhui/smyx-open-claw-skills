---
name: "smyx-uv-safety-monitor-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Measured UV Irradiance Integral | 实测紫外辐照量复核"
description: "Integrate calibrated UV meter readings across observed intervals and report missing coverage. | 在已覆盖时段内积分紫外仪表读数，并给出采样缺口。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Measured UV Irradiance Integral | 实测紫外辐照量复核

Integrate calibrated UV meter readings across observed intervals and report missing coverage.

在已覆盖时段内积分紫外仪表读数，并给出采样缺口。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_uv_safety_monitor_analysis --input ./record.csv --consent --max-gap-s 12
```

Input uses the CSV columns `elapsed_s,irradiance_uw_cm2` in this order.

CSV 表头按顺序填写 `elapsed_s,irradiance_uw_cm2`。

辐照度单位为微瓦每平方厘米。用记录仪预期的最大时间间隔明确计入积分的区间。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
