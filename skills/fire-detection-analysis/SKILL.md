---
name: fire-detection-analysis
version: 1.0.1
license: MIT-0
displayName: Selected Clip Open-Flame Review | 选定画面明火线索复核
description: Review selected media for visible open-flame shapes. | 复核所选画面中可见的明火形态。
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Selected Clip Open-Flame Review | 选定画面明火线索复核

Review selected media for visible open-flame shapes. 复核所选画面中可见的明火形态。

Use Python 3.11 or newer. Supported formats are MP4, MOV, AVI, JPEG, PNG, or WebP. Install Ollama and download the model before selecting media. Ask for explicit approval to process the selected local file or files before running. Run from the installed skill directory.

使用 Python 3.11 或更高版本。支持 MP4, MOV, AVI, JPEG, PNG, or WebP。 模型版需要安装 Ollama，并在选片前准备好模型。 在运行前取得用户对本次所选本机素材的明确同意，从技能安装目录执行。

```sh
python -m pip install -r requirements.txt
ollama pull qwen3-vl:2b-instruct
python -m scripts.fire_detection_analysis --input ./clip.mp4 --consent
```

Review the original scene and use suitable site equipment for live alarm and safety. 请回看原片判断环境条件。现场警报与安全确认依赖适用的设备和人工检查。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
