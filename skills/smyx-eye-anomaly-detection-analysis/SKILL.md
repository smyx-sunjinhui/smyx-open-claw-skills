---
name: "smyx-eye-anomaly-detection-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Eye Photograph Exposure Review | 眼部照片曝光复核"
description: "Check dark and very bright areas across three bands of a manually selected eye crop. | 将手动选取的眼部区域纵向分成三段，复核暗部和高亮像素占比。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Eye Photograph Exposure Review | 眼部照片曝光复核

Check dark and very bright areas across three bands of a manually selected eye crop.

将手动选取的眼部区域纵向分成三段，复核暗部和高亮像素占比。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected JPG file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 JPG 文件。

```sh
python3 -m scripts.smyx_eye_anomaly_detection_analysis --input ./record.jpg --consent --region 25,25,75,75
```

Choose a single JPEG or PNG.

Install the bundled Pillow dependency. Coordinates are left, top, right and bottom as integer percentages after orientation correction. Output is a photo exposure measurement.

安装依赖后手动框选。结果是拍摄曝光及取景复核记录。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
