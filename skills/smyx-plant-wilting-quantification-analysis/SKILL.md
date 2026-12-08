---
name: smyx-plant-wilting-quantification-analysis
version: 1.0.26
license: MIT-0
displayName: Plant Green Outline Change Measurement | 植株轮廓下移测量
description: Compare the vertical center of the visible green plant silhouette across two photos. | 对比两张同机位照片中植株绿色轮廓的垂直中心。
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Plant Green Outline Change Measurement | 植株轮廓下移测量

Compare the vertical center of the visible green plant silhouette across two photos. 对比两张同机位照片中植株绿色轮廓的垂直中心。

Use Python 3.11 or newer and one of the supported formats, JPEG, PNG, WebP. Obtain explicit approval to read the selected files. Run the command from the installed skill directory.

使用 Python 3.11 或更高版本，支持 JPEG, PNG, WebP。 读取所选素材前先取得本次明确同意，从技能安装目录运行。

```sh
python -m pip install -r requirements.txt
python -m scripts.smyx_plant_wilting_quantification_analysis --before ./before.jpg --after ./after.jpg --consent
```

A positive difference indicates a lower green center within the view. Use the same camera position and keep other greenery out of the selected region. 差值为正表示画面内绿色区域中心下移。请使用相同机位，选区内避免其他绿色物体。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
