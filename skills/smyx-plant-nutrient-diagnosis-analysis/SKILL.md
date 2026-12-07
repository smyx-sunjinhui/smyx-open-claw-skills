---
name: smyx-plant-nutrient-diagnosis-analysis
version: 1.0.20
license: MIT-0
displayName: Leaf Edge and Center Color Comparison | 叶缘与叶心颜色对比
description: Compare yellow and green area fractions in two regions of a leaf photograph. | 测量同一张叶片照片中叶缘与叶心的黄色、绿色面积占比。
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Leaf Edge and Center Color Comparison | 叶缘与叶心颜色对比

Compare yellow and green area fractions in two regions of a leaf photograph. 测量同一张叶片照片中叶缘与叶心的黄色、绿色面积占比。

Use Python 3.11 or newer. Supported formats are JPEG, PNG, or WebP. Ask for explicit approval to process the selected local file or files before running. Run from the installed skill directory.

使用 Python 3.11 或更高版本。支持 JPEG, PNG, or WebP。 在运行前取得用户对本次所选本机素材的明确同意，从技能安装目录执行。

```sh
python -m pip install -r requirements.txt
python -m scripts.smyx_plant_nutrient_diagnosis_analysis --input ./leaf.jpg --edge 20 25 35 55 --center 44 32 62 57 --consent
```

Place both rectangles entirely within the visible leaf. The result includes the differences between the two selected regions. 将两个选区都放在叶片可见范围内。输出包含两个选区的颜色比例和差值，供结合实地测量复核。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
