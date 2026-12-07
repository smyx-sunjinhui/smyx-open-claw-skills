---
name: smyx-reptile-thermoregulation-behavior-analysis
version: 1.0.25
license: MIT-0
displayName: "Reptile Basking and Hiding Observation | 爬宠晒点与躲避观察"
description: "Review visible movement, hiding or resting in reptile footage. | 复核爬宠可见的移动、躲避或停留。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Reptile Basking and Hiding Observation | 爬宠晒点与躲避观察

Review visible movement, hiding or resting in reptile footage. 复核爬宠可见的移动、躲避或停留。

## Run locally | 本机运行

Install Python 3.11 or newer and Ollama. Download dependencies and the model before selecting the clip. Obtain the user's explicit approval for the selected local MP4, MOV or AVI. The command runs from the installed skill folder and samples up to four frames spaced four seconds apart near the start of the clip. It reviews visual information only.

准备 Python 3.11 或更高版本和 Ollama，选片前安装依赖和模型。仅处理用户本次明确同意使用的本机 MP4、MOV 或 AVI 文件。从已安装的技能目录执行，最多抽取片段开头间隔约四秒的四帧。不处理声音。

```sh
python -m pip install -r requirements.txt
ollama pull qwen3-vl:2b-instruct
python -m scripts.smyx_reptile_thermoregulation_behavior_analysis --input ./clip.mp4 --consent
```

## Output | 输出

The JSON contains the observed category, the sample count and interval, and what needs review. If the model returns an unsupported response, the result explicitly asks for manual review. An unclear finding indicates insufficient visible evidence or a model response that needs review. Temperature, zone preference and longer behavior patterns need separate measurements.

JSON 包含观察类别、抽样帧数、间隔和待复核条件。画面证据不足时返回无法确认。模型回包异常时提示回看原片。体温、温区偏好和长期活动需另行测量。

[Privacy and local processing | 隐私和本机处理](PRIVACY.md)
