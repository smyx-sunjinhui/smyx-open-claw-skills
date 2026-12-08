---
name: "smyx-pet-drying-box-heat-stress-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Drying Compartment Reading Review | 宠物烘干箱温湿度记录复核"
description: "Flag chamber temperature samples above the operator's selected review limit. | 根据操作方设置的复核值标记烘干箱的温度读数，保留该时点湿度。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Drying Compartment Reading Review | 宠物烘干箱温湿度记录复核

Flag chamber temperature samples above the operator's selected review limit.

根据操作方设置的复核值标记烘干箱的温度读数，保留该时点湿度。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_pet_drying_box_heat_stress_analysis --input ./record.csv --consent --review-above-c 38
```

Input uses the CSV columns `elapsed_s,chamber_temp_c,relative_humidity_pct` in this order.

CSV 表头按顺序填写 `elapsed_s,chamber_temp_c,relative_humidity_pct`。

输入实际设备或独立仪表读数。复核值来自使用者确认的设备记录方案。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
