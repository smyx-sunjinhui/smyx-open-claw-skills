---
name: "smyx-pet-pica-behavior-recognition-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Pet Mouth and Object Geometry Review | 宠物口部与物件标注复核"
description: "Review projected distance between a marked mouth point and a marked object in a set of labeled frames. | 按用户标注的画面坐标核对宠物口部与物件的二维距离。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Pet Mouth and Object Geometry Review | 宠物口部与物件标注复核

Review projected distance between a marked mouth point and a marked object in a set of labeled frames.

按用户标注的画面坐标核对宠物口部与物件的二维距离。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_pet_pica_behavior_recognition_analysis --input ./record.csv --consent --max-gap-pct 3
```

Input uses the CSV columns `time_s,mouth_x,mouth_y,left,top,right,bottom` in this order.

CSV 表头按顺序填写 `time_s,mouth_x,mouth_y,left,top,right,bottom`。

All positions are percentages of a single frame, with mouth position and object bounds recorded together. Provide a gap tolerance for playback review.

填写同一帧内口部位置与物件边界百分比。结果标出待回看时点，遮挡时由观察员补充样本。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
