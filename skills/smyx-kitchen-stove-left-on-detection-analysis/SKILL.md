---
name: smyx-kitchen-stove-left-on-detection-analysis
version: 1.0.27
license: MIT-0
displayName: Gas Burner Blue Color Review | 燃气灶头蓝光复核
description: Measure distinctly blue areas in an image or clip of a selected gas burner. | 测量用户选定的燃气灶头画面中的可见蓝色区域。
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Gas Burner Blue Color Review | 燃气灶头蓝光复核

Measure distinctly blue areas in an image or clip of a selected gas burner. 测量用户选定的燃气灶头画面中的可见蓝色区域。

Use Python 3.11 or newer. Supported formats are MP4, MOV, AVI, JPEG, PNG, or WebP. Ask for explicit approval to process the selected local file or files before running. Run from the installed skill directory.

使用 Python 3.11 或更高版本。支持 MP4, MOV, AVI, JPEG, PNG, or WebP。 在运行前取得用户对本次所选本机素材的明确同意，从技能安装目录执行。

```sh
python -m pip install -r requirements.txt
python -m scripts.smyx_kitchen_stove_left_on_detection_analysis --input ./burner.jpg --region 20 20 80 80 --consent
```

Verify that the selection is a real gas burner. The result reports visible blue area fractions for the selected frames. Blue reflections or indicators can contribute. 先确认选区确实包含燃气灶头。结果给出抽样帧中的可见蓝色面积占比。蓝色反光或指示灯也会贡献占比，请在现场确认开关和阀门状态。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
