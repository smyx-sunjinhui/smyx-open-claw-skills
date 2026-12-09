---
name: "smyx-thermal-fever-screening-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Thermal Instrument Comparison | 热像与参照读数复核"
description: "Compare paired Celsius readings from a thermal instrument and a reference instrument to check measurement differences. | 对照热像仪与参照仪器的成对摄氏读数，统计测量差值和超出所选允差的记录。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Thermal Instrument Comparison | 热像与参照读数复核

Compare paired Celsius readings from a thermal instrument and a reference instrument to check measurement differences.

对照热像仪与参照仪器的成对摄氏读数，统计测量差值和超出所选允差的记录。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_thermal_fever_screening_analysis --input ./record.csv --consent --tolerance-c 0.5
```

Input uses the CSV columns `thermal_c,reference_c` in this order.

CSV 表头按顺序填写 `thermal_c,reference_c`。

Use paired instrument measurements in Celsius, with the same measurement protocol throughout the file. Choose a comparison tolerance. Report signed and absolute differences.

使用同一测量流程下成对的摄氏读数。输入允差后汇总有符号差值、绝对差值和超过允差的对数，用于测量记录复核。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
