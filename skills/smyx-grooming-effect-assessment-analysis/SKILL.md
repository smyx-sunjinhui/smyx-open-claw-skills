---
name: smyx-grooming-effect-assessment-analysis
version: 1.0.26
license: MIT-0
displayName: "Pet Grooming Appearance Review | 宠物梳理外观复核"
description: "Record visible coat texture, loose fur or grooming tools. | 记录宠物被毛纹理、浮毛或正在使用的工具。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Pet Grooming Appearance Review | 宠物梳理外观复核

Record visible coat texture, loose fur or grooming tools. 记录宠物被毛纹理、浮毛或正在使用的工具。

## Local use | 本机使用

Install Python 3.11 or newer on macOS or Linux. Choose a file you have permission to use and explicitly approve the current run. / 在 macOS 或 Linux 上使用 Python 3.11 或更新版本，仅处理本次明确授权的本机素材。

The skill accepts local MP4, MOV, AVI and still JPEG, PNG or WebP files. / 支持本机 MP4、MOV、AVI 和静态 JPEG、PNG 或 WebP。 A video supplies one opening sample. / 视频使用开头一帧。

Install Ollama and download the model before selecting your media. / 先安装 Ollama 并下载本机模型。

```sh
python -m pip install -r requirements.txt
ollama pull qwen3-vl:2b-instruct
python -m scripts.smyx_grooming_effect_assessment_analysis --input ./clip.mp4 --consent
```

## Output | 输出

Read the JSON observation and review conditions. Review uncertain findings in the original file. Use comparable before and after views to assess changes. / 查看 JSON 中的观察和待复核项，必要时回看原始素材。效果需由角度一致的前后画面对照。

[Privacy and local processing | 隐私和本机处理](PRIVACY.md)
