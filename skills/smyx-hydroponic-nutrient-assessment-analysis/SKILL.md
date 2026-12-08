---
name: smyx-hydroponic-nutrient-assessment-analysis
version: 1.0.27
license: MIT-0
displayName: Hydroponic EC Trend | 水培营养液电导率记录复核
description: Summarize the range and trend of actual hydroponic electrical conductivity readings. | 根据水培营养液电导率的实测记录，汇总读数范围和变化。
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Hydroponic EC Trend | 水培营养液电导率记录复核

Summarize the range and trend of actual hydroponic electrical conductivity readings. 根据水培营养液电导率的实测记录，汇总读数范围和变化。

Use Python 3.11 or newer and one of the supported formats, UTF-8 CSV. Obtain explicit approval to read the selected files. Run the command from the installed skill directory.

使用 Python 3.11 或更高版本，支持 UTF-8 CSV。 读取所选素材前先取得本次明确同意，从技能安装目录运行。

```sh
python -m pip install -r requirements.txt
python -m scripts.smyx_hydroponic_nutrient_assessment_analysis --input ./ec.csv --consent
```

CSV columns in order are `elapsed_hours,ec_ms_cm`. Record conductivity in mS/cm. CSV 表头依次为 `elapsed_hours,ec_ms_cm`，电导率用 mS/cm 记录。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
