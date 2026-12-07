---
name: smyx-fish-isolation-detection-analysis
version: 1.0.26
license: MIT-0
displayName: Fish Grouping View Review | 鱼群同框观察
description: Review whether one or more fish can be seen in a selected view. | 复核所选水族画面中是一条还是多条鱼。
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Fish Grouping View Review | 鱼群同框观察

Review whether one or more fish can be seen in a selected view. 复核所选水族画面中是一条还是多条鱼。

Use Python 3.11 or newer. Supported formats are MP4, MOV, AVI, JPEG, PNG, or WebP. Install Ollama and download the model before selecting media. Ask for explicit approval to process the selected local file or files before running. Run from the installed skill directory.

使用 Python 3.11 或更高版本。支持 MP4, MOV, AVI, JPEG, PNG, or WebP。 模型版需要安装 Ollama，并在选片前准备好模型。 在运行前取得用户对本次所选本机素材的明确同意，从技能安装目录执行。

```sh
python -m pip install -r requirements.txt
ollama pull qwen3-vl:2b-instruct
python -m scripts.smyx_fish_isolation_detection_analysis --input ./clip.mp4 --consent
```

Use continuous views of the whole tank to determine whether one fish stays apart. 是否持续离群需要结合覆盖整个鱼缸的连续画面。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
