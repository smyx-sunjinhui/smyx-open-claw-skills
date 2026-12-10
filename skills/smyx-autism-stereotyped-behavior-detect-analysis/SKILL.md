---
name: "smyx-autism-stereotyped-behavior-detect-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Accelerometer repetition review | 加速度序列重复周期复核"
description: "Find a candidate repeat interval in a selected, uniformly sampled accelerometer segment. | 从等间隔采样的三轴加速度片段中复核可能的重复周期。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Accelerometer repetition review | 加速度序列重复周期复核

Find a candidate repeat interval in a selected, uniformly sampled accelerometer segment.

从等间隔采样的三轴加速度片段中复核可能的重复周期。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_autism_stereotyped_behavior_detect_analysis --input ./record.csv --consent
```

Input uses the CSV columns `time_s,ax_g,ay_g,az_g` in this order.

CSV 表头按顺序填写 `time_s,ax_g,ay_g,az_g`。

Use one continuous segment from the same placement. Enter time in seconds and acceleration in g. Interpret the result as a signal pattern and confirm the actual movement with the original record. 输入为同一佩戴位置的连续记录，输出为加速度幅值中的周期线索。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
