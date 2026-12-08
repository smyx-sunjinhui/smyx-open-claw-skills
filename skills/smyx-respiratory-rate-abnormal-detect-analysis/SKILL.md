---
name: "smyx-respiratory-rate-abnormal-detect-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Resting Breathing Count Comparison | 宠物静息呼吸标注前后对比"
description: "Compare current timed breathing counts with the same pet's recorded resting baseline. | 用同一宠物静息时的带时间基准计数作前后对照。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Resting Breathing Count Comparison | 宠物静息呼吸标注前后对比

Compare current timed breathing counts with the same pet's recorded resting baseline.

用同一宠物静息时的带时间基准计数作前后对照。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_respiratory_rate_abnormal_detect_analysis --input ./record.csv --consent
```

Input uses the CSV columns `start_s,end_s,breathing_cycles,period` in this order.

CSV 表头按顺序填写 `start_s,end_s,breathing_cycles,period`。

period 填 baseline 或 current，各窗不重叠。比较在可比姿势及测量口径下进行。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
