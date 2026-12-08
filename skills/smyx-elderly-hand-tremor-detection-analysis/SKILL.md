---
name: "smyx-elderly-hand-tremor-detection-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Marked Hand Motion Measurement | 手部标注位移与参照物复核"
description: "Measure marked hand displacement in a fixed plane with a visible reference. | 根据同一平面的手部标记和固定参照，计算可见采样位移。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Marked Hand Motion Measurement | 手部标注位移与参照物复核

Measure marked hand displacement in a fixed plane with a visible reference.

根据同一平面的手部标记和固定参照，计算可见采样位移。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_elderly_hand_tremor_detection_analysis --input ./record.csv --consent --px-per-mm 4
```

Input uses the CSV columns `elapsed_s,hand_x_px,hand_y_px,reference_x_px,reference_y_px` in this order.

CSV 表头按顺序填写 `elapsed_s,hand_x_px,hand_y_px,reference_x_px,reference_y_px`。

用同一平面的标尺校准像素每毫米。记录同一标记点与固定参照点，适合复核取景下的相对位移。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
