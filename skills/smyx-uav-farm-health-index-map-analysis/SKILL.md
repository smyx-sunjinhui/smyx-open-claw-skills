---
name: "smyx-uav-farm-health-index-map-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Aligned Reflectance NDVI Grid | 农田红光与近红外 NDVI 网格"
description: "Compute an NDVI grid from aligned calibrated red and near-infrared reflectance. | 从已配准的红光与近红外反射率计算 NDVI 网格和缺测格。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Aligned Reflectance NDVI Grid | 农田红光与近红外 NDVI 网格

Compute an NDVI grid from aligned calibrated red and near-infrared reflectance.

从已配准的红光与近红外反射率计算 NDVI 网格和缺测格。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_uav_farm_health_index_map_analysis --input ./record.csv --consent
```

Input uses the CSV columns `row,column,red,near_ir` in this order.

CSV 表头按顺序填写 `row,column,red,near_ir`。

行列从零起，按上到下左到右。反射率用 0 至 1 小数，缺测格省略，总网格不超过四万个单元。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
