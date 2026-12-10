---
name: "contactless-vital-signs-monitoring-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Pulse and breathing readings review | 脉搏与呼吸读数复核"
description: "Summarize already recorded pulse and breathing rates, paired observations and sampling gaps. | 对已记录的脉搏与呼吸读数做范围、配对数量和采样间隔复核。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Pulse and breathing readings review | 脉搏与呼吸读数复核

Summarize already recorded pulse and breathing rates, paired observations and sampling gaps.

对已记录的脉搏与呼吸读数做范围、配对数量和采样间隔复核。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.contactless_vital_signs_monitoring_analysis --input ./record.csv --consent --max-gap-s 3
```

Input uses the CSV columns `time_s,pulse_bpm,breaths_per_min` in this order.

CSV 表头按顺序填写 `time_s,pulse_bpm,breaths_per_min`。

Enter time in seconds and rates per minute from the confirmed source device or exported measurements. Leave a missing measurement blank. Review source quality and sampling gaps before interpreting differences. 输入使用已确认来源的设备读数或导出表，空白表示缺测。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
