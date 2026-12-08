---
name: "smyx-pet-body-condition-score-3d-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Multi-view Pet Shape Measurements | 宠物多视角轮廓尺寸复核"
description: "Compare the lengths and ratios of corresponding marks from independently calibrated pet silhouettes. | 从独立校准的视角复核宠物轮廓上对应标记的长度和比例。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Multi-view Pet Shape Measurements | 宠物多视角轮廓尺寸复核

Compare the lengths and ratios of corresponding marks from independently calibrated pet silhouettes.

从独立校准的视角复核宠物轮廓上对应标记的长度和比例。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_pet_body_condition_score_3d_analysis --input ./record.csv --consent
```

Input uses the CSV columns `view,axis,pixels,scale_cm_per_pixel` in this order.

CSV 表头按顺序填写 `view,axis,pixels,scale_cm_per_pixel`。

填写同一姿态中的 top 和 side，axis 使用 torso_length 或 torso_cross。每个视角各记录两条对应轴的标尺数据。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
