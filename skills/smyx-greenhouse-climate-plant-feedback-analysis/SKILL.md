---
name: "smyx-greenhouse-climate-plant-feedback-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Greenhouse Climate Reading Review | 温室温湿度读数复核"
description: "Flag logged temperature and humidity samples outside operator-selected bands. | 用操作方给出的范围标记温室温湿度记录中超出范围的取样点。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Greenhouse Climate Reading Review | 温室温湿度读数复核

Flag logged temperature and humidity samples outside operator-selected bands.

用操作方给出的范围标记温室温湿度记录中超出范围的取样点。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_greenhouse_climate_plant_feedback_analysis --input ./record.csv --consent --temp-low 18 --temp-high 27 --rh-low 60 --rh-high 90
```

Input uses the CSV columns `elapsed_min,temperature_c,relative_humidity_pct` in this order.

CSV 表头按顺序填写 `elapsed_min,temperature_c,relative_humidity_pct`。

按分钟、摄氏度和百分比录入，温湿度范围由使用者设置。结果以实际采样点为单位。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
