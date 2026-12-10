---
name: "smyx-infant-stool-color-abnormality-analysis"
version: "1.2.1"
license: "MIT-0"
displayName: "Photograph Color Reference Review | 照片区域颜色与灰卡对照"
description: "Measure a selected sample color relative to a neutral gray patch captured in the same photograph. | 用同一照片内的中性灰卡作参考，测量手动框选区域的相对颜色。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Photograph Color Reference Review | 照片区域颜色与灰卡对照

Measure a selected sample color relative to a neutral gray patch captured in the same photograph.

用同一照片内的中性灰卡作参考，测量手动框选区域的相对颜色。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected JPG file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 JPG 文件。

```sh
python3 -m scripts.smyx_infant_stool_color_abnormality_analysis --input ./record.jpg --consent --region 30,32,70,68 --neutral-region 68,5,95,19
```

Choose a single JPEG or PNG.

Install dependencies from requirements.txt. Choose the sample and a neutral gray reference using four integer coordinates in percent. Review the color record with the original lighting.

需要同光照、同照片内的中性灰参考。结果可用于记录外观色值。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
