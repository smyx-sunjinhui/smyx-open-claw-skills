---
name: smyx-leaf-curling-scorch-diagnosis-analysis
version: 1.0.26
license: MIT-0
displayName: "Leaf Edge Appearance Review | 叶缘卷曲与干枯观察"
description: "Record visible leaf-edge curling or color change. | 记录近照中可见的叶缘卷曲与干枯变色。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Leaf Edge Appearance Review | 叶缘卷曲与干枯观察

Record visible leaf-edge curling or color change. 记录近照中可见的叶缘卷曲与干枯变色。

## Local use | 本机使用

Install Python 3.11 or newer on macOS or Linux. Choose a file you have permission to use and explicitly approve the current run. / 在 macOS 或 Linux 上使用 Python 3.11 或更新版本，仅处理本次明确授权的本机素材。

The skill accepts local MP4, MOV, AVI and still JPEG, PNG or WebP files. / 支持本机 MP4、MOV、AVI 和静态 JPEG、PNG 或 WebP。 A video supplies one opening sample. / 视频使用开头一帧。

Install Ollama and download the model before selecting your media. / 先安装 Ollama 并下载本机模型。

```sh
python -m pip install -r requirements.txt
ollama pull qwen3-vl:2b-instruct
python -m scripts.smyx_leaf_curling_margin_scorch_diagnosis_analysis --input ./clip.mp4 --consent
```

## Output | 输出

Read the JSON observation and review conditions. Review uncertain findings in the original file. Cause and treatment require growing conditions and professional assessment. / 查看 JSON 中的观察和待复核项，必要时回看原始素材。形成原因需结合栽培条件另行核对。

[Privacy and local processing | 隐私和本机处理](PRIVACY.md)
