---
name: "smyx-elderly-nightmare-startle-detect-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Abrupt Acceleration Change Review | 突然移动的加速度时点复核"
description: "Mark abrupt changes above a selected threshold in a timestamped three-axis acceleration recording. | 按用户给定阈值标出三轴加速度记录中的突变片段。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Abrupt Acceleration Change Review | 突然移动的加速度时点复核

Mark abrupt changes above a selected threshold in a timestamped three-axis acceleration recording.

按用户给定阈值标出三轴加速度记录中的突变片段。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_elderly_nightmare_startle_detect_analysis --input ./record.csv --consent --threshold-g-per-s 10
```

Input uses the CSV columns `time_s,ax_g,ay_g,az_g` in this order.

CSV 表头按顺序填写 `time_s,ax_g,ay_g,az_g`。

Provide times in seconds and raw acceleration in g. Sampling gaps over 0.1 seconds interrupt the observation. Timestamps refer to sample marks.

提供秒级时间戳及三轴加速度，单位为 g。相邻样本超过 0.1 秒按缺失处理。阈值单位为 g/s，结果用于回看片段。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
