---
name: "smyx-plant-night-respiration-rate-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Paired Plant Chamber CO₂ Trend | 植物暗室与空白对照二氧化碳变化"
description: "Calculate the paired change in CO₂ from a dark plant chamber and blank chamber. | 计算植物暗室与同期空白对照的二氧化碳浓度变化和差值速率。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Paired Plant Chamber CO₂ Trend | 植物暗室与空白对照二氧化碳变化

Calculate the paired change in CO₂ from a dark plant chamber and blank chamber.

计算植物暗室与同期空白对照的二氧化碳浓度变化和差值速率。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_plant_night_respiration_rate_analysis --input ./record.csv --consent
```

Input uses the CSV columns `elapsed_s,plant_co2_ppm,blank_co2_ppm` in this order.

CSV 表头按顺序填写 `elapsed_s,plant_co2_ppm,blank_co2_ppm`。

填写同一计时点的两路仪表浓度，测量跨度至少一秒。输出单位是 ppm 和 ppm 每分钟。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
