---
name: "smyx-vocalization-health-analysis-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Barn Sound-level Occupancy | 畜禽舍录音声响分布复核"
description: "Measure above-threshold sound occupancy by time bin in a selected barn recording. | 对选定畜禽舍录音计算分时段声响占比和峰值电平。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Barn Sound-level Occupancy | 畜禽舍录音声响分布复核

Measure above-threshold sound occupancy by time bin in a selected barn recording.

对选定畜禽舍录音计算分时段声响占比和峰值电平。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected WAV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 WAV 文件。

```sh
python3 -m scripts.smyx_vocalization_health_analysis_analysis --input ./record.wav --consent --bin-seconds 2 --threshold-dbfs -36
```

Input uses a 16-bit PCM WAV recording.

格式为 16 位 PCM WAV。输出是相对数字电平和占比，适用于同一设备设置下的回听对照。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
