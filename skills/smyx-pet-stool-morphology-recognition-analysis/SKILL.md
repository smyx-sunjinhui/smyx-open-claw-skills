---
name: "smyx-pet-stool-morphology-recognition-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Pet Waste Photograph Outline Review | 宠物排泄物照片外形复核"
description: "Measure a visible dark sample outline and width-to-height ratio in a selected photograph region with a light background. | 在浅色背景、手工圈定的照片区域内测量深色样本外形和宽高比。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Pet Waste Photograph Outline Review | 宠物排泄物照片外形复核

Measure a visible dark sample outline and width-to-height ratio in a selected photograph region with a light background.

在浅色背景、手工圈定的照片区域内测量深色样本外形和宽高比。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected JPG file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 JPG 文件。

```sh
python3 -m scripts.smyx_pet_stool_morphology_recognition_analysis --input ./record.jpg --consent --region 0,0,100,100 --dark-cutoff 105
```

Choose a single JPEG or PNG.

Install the bundled Pillow dependency. Select one sample against a pale, even background and adjust the gray-level cutoff from 1 to 254. Output a box local to the selected crop if the foreground is distinguishable.

用单一样本近景，在浅且均匀的背景中测量，光照变化时人工复核。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
