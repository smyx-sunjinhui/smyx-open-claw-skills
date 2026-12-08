---
name: "smyx-livestock-fever-detection-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Livestock Thermometer Record Review | 畜禽体温实测记录复核"
description: "Review an individual animal's measured thermometer readings and an optional operator review limit. | 复核同一只畜禽的实测体温记录，并标记超过操作方所给复核值的记录。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Livestock Thermometer Record Review | 畜禽体温实测记录复核

Review an individual animal's measured thermometer readings and an optional operator review limit.

复核同一只畜禽的实测体温记录，并标记超过操作方所给复核值的记录。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_livestock_fever_detection_analysis --input ./record.csv --consent
```

Input uses the CSV columns `elapsed_min,measured_temperature_c` in this order.

CSV 表头按顺序填写 `elapsed_min,measured_temperature_c`。

只录入实际温度计读数。可按已约定的记录规则传入复核值。输出供这批记录复查。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
