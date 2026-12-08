---
name: smyx-plant-growth-stage-detection-analysis
version: 1.0.27
license: MIT-0
displayName: Plant Growth Sampling Timeline | 植物花果阶段抽样时间线
description: List the visible leaves, flowers, or fruit separately at each sampled offset in a selected plant clip. | 逐个记录所选植物短片的抽样时点可见叶丛、花朵或果实。
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Plant Growth Sampling Timeline | 植物花果阶段抽样时间线

Compare each sampled view in order. The JSON contains the nominal sampling offset and observed category for each window. 按时间顺序查看各次抽样。JSON 为每个窗口分别记录抽样偏移与可见类别。

Use Python 3.11 or newer and one of the supported formats, JPEG, PNG, WebP, MP4, MOV, AVI. Install Ollama and the model before selecting media. Obtain explicit approval to read the selected files. Run the command from the installed skill directory.

使用 Python 3.11 或更高版本，支持 JPEG, PNG, WebP, MP4, MOV, AVI。 选片前安装 Ollama 和模型。 读取所选素材前先取得本次明确同意，从技能安装目录运行。

```sh
python -m pip install -r requirements.txt
ollama pull qwen3-vl:2b-instruct
python -m scripts.smyx_plant_growth_stage_detection_analysis --input ./clip.mp4 --consent
```

Use multiple dated views of the same plant to compare its growth stages. 完整生长阶段请对照同株不同日期的画面。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
