---
name: "smyx-reptile-excrement-analysis-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Reptile sample photo measurement | 爬宠样本照片尺度复核"
description: "Measure a selected span in a reptile sample photograph against a visible ruler. | 通过同一画面内可见标尺测量用户选定的爬宠样本跨度。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Reptile sample photo measurement | 爬宠样本照片尺度复核

Measure a selected span in a reptile sample photograph against a visible ruler.

通过同一画面内可见标尺测量用户选定的爬宠样本跨度。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected JPG file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 JPG 文件。

```sh
python3 -m scripts.smyx_reptile_excrement_analysis_analysis --input ./record.jpg --consent --segment 200,210,500,210 --ruler 200,90,400,90 --ruler-mm 20
```

Choose a single JPEG or PNG.

Install requirements.txt. Mark segment and ruler endpoints as x1,y1,x2,y2 in pixels in the upright photograph. Keep the ruler parallel to the camera plane and beside the sample. Use the exact ruler length between the chosen marks with --ruler-mm. User-supplied endpoints and perspective limit precision. 安装 requirements.txt，按正向照片的像素坐标选定样本与标尺的两组端点，量取相同平面上的可见跨度。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
