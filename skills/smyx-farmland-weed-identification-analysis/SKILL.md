---
name: smyx-farmland-weed-identification-analysis
version: 1.0.24
license: MIT-0
displayName: Crop Row Gap View Review | 田间作物行间复核
description: Review a section of field footage for discernible crop rows and gaps. | 复核所选田间画面中的作物行、间隙及其可见条件。
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Crop Row Gap View Review | 田间作物行间复核

Review a section of field footage for discernible crop rows and gaps. 复核所选田间画面中的作物行、间隙及其可见条件。

Use Python 3.11 or newer and one of the supported formats, JPEG, PNG, WebP, MP4, MOV, AVI. Install Ollama and the model before selecting media. Obtain explicit approval to read the selected files. Run the command from the installed skill directory.

使用 Python 3.11 或更高版本，支持 JPEG, PNG, WebP, MP4, MOV, AVI。 选片前安装 Ollama 和模型。 读取所选素材前先取得本次明确同意，从技能安装目录运行。

```sh
python -m pip install -r requirements.txt
ollama pull qwen3-vl:2b-instruct
python -m scripts.smyx_farmland_weed_identification_analysis --input ./clip.mp4 --consent
```

Use a closer view and a confirmed crop row before recording suspected weeds. 需要核对杂草时请补拍近照，并先确认作物行位置。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
