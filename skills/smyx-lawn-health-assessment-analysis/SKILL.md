---
name: smyx-lawn-health-assessment-analysis
version: 1.0.27
license: MIT-0
displayName: Turf Green Cover Measurement | 草坪可见绿色覆盖测量
description: Measure green-colored coverage in a user-selected turf region. | 测量所选草坪区域内可见绿色像素的面积占比。
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Turf Green Cover Measurement | 草坪可见绿色覆盖测量

Measure green-colored coverage in a user-selected turf region. 测量所选草坪区域内可见绿色像素的面积占比。

Use Python 3.11 or newer and one of the supported formats, JPEG, PNG, WebP, MP4, MOV, AVI. Obtain explicit approval to read the selected files. Run the command from the installed skill directory.

使用 Python 3.11 或更高版本，支持 JPEG, PNG, WebP, MP4, MOV, AVI。 读取所选素材前先取得本次明确同意，从技能安装目录运行。

```sh
python -m pip install -r requirements.txt
python -m scripts.smyx_lawn_health_assessment_analysis --input ./lawn.jpg --region 10 10 90 90 --consent
```

Select turf only. The JSON reports green coverage per sampled frame. 选区尽量只包含草坪。JSON 按抽样帧给出绿色占比，适合对照同光线下的画面。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
