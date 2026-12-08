---
name: smyx-fish-fry-growth-measurement-analysis
version: 1.0.26
license: MIT-0
displayName: Calibrated Fish Length Measurement | 鱼体标尺测长与变化
description: Calculate straight fish length from marked endpoints and an in-plane reference scale. | 使用照片中的鱼体端点和同平面参照物计算直线长度。
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Calibrated Fish Length Measurement | 鱼体标尺测长与变化

Calculate straight fish length from marked endpoints and an in-plane reference scale. 使用照片中的鱼体端点和同平面参照物计算直线长度。

Use Python 3.11 or newer and one of the supported formats, JPEG, PNG, WebP. Obtain explicit approval to read the selected files. Run the command from the installed skill directory.

使用 Python 3.11 或更高版本，支持 JPEG, PNG, WebP。 读取所选素材前先取得本次明确同意，从技能安装目录运行。

```sh
python -m pip install -r requirements.txt
python -m scripts.smyx_fish_fry_growth_measurement_analysis --input ./fish.jpg --fish 25 48 79 48 --reference 30 75 64 75 --reference-mm 20 --previous-mm 29 --consent
```

Mark points as percentages from the top left of the oriented image. Put both endpoints and the reference in the same view. An earlier measurement adds the length change. 按图片正向显示后的左上角为原点，用 0 到 100 的百分比标记鱼体和参照物端点。可录入上次测量值计算变化。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
