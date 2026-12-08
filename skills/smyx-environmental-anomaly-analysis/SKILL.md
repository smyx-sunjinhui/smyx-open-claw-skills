---
name: smyx-environmental-anomaly-analysis
version: 1.0.24
license: MIT-0
displayName: Outdoor Plume View Review | 户外羽流形态复核
description: Review aerial or satellite images for a localized visible plume. | 复核航空或卫星画面中是否有局部向外延伸的可见羽流。
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Outdoor Plume View Review | 户外羽流形态复核

Review aerial or satellite images for a localized visible plume. 复核航空或卫星画面中是否有局部向外延伸的可见羽流。

Use Python 3.11 or newer and one of the supported formats, JPEG, PNG, WebP, MP4, MOV, AVI. Install Ollama and the model before selecting media. Obtain explicit approval to read the selected files. Run the command from the installed skill directory.

使用 Python 3.11 或更高版本，支持 JPEG, PNG, WebP, MP4, MOV, AVI。 选片前安装 Ollama 和模型。 读取所选素材前先取得本次明确同意，从技能安装目录运行。

```sh
python -m pip install -r requirements.txt
ollama pull qwen3-vl:2b-instruct
python -m scripts.smyx_environmental_anomaly_analysis --input ./clip.mp4 --consent
```

Use independent location, time, and environmental observations to establish the material or source. 羽流材质与来源需结合地点、时间和其他现场观测。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
