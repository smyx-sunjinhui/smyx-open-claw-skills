---
name: "smyx-plant-vitality-index-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Plant Leaf-growth Measurements | 植物叶面积与叶数趋势复核"
description: "Compare measured leaf area, visible leaf count and greenness for one plant across dates. | 按观测日期复核同一株植物的投影叶面积、可见叶数和绿度变化。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Plant Leaf-growth Measurements | 植物叶面积与叶数趋势复核

Compare measured leaf area, visible leaf count and greenness for one plant across dates.

按观测日期复核同一株植物的投影叶面积、可见叶数和绿度变化。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_plant_vitality_index_analysis --input ./record.csv --consent
```

Input uses the CSV columns `date,area_mm2,visible_leaves,greenness_0_255` in this order.

CSV 表头按顺序填写 `date,area_mm2,visible_leaves,greenness_0_255`。

使用同一株或同一已标定选区、统一比例和成像条件。面积使用平方毫米，绿度采用同一 0–255 量表。各项分别比较首末观测。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
