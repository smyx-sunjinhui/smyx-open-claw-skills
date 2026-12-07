---
name: outdoor-monitoring-analysis
version: 1.0.27
license: MIT-0
displayName: "Outdoor Scene Review | 户外画面观察"
description: "Summarize prominent outdoor surroundings in user-selected footage. | 归纳用户选定片段中清楚可见的户外环境。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Outdoor Scene Review | 户外画面观察

Summarize prominent outdoor surroundings in user-selected footage. 归纳用户选定片段中清楚可见的户外环境。

## Local use | 本机使用

Install Python 3.11 or newer on macOS or Linux. Choose a file you have permission to use and explicitly approve the current run. / 在 macOS 或 Linux 上使用 Python 3.11 或更新版本，仅处理本次明确授权的本机素材。

The skill accepts local MP4, MOV, AVI and still JPEG, PNG or WebP files. / 支持本机 MP4、MOV、AVI 和静态 JPEG、PNG 或 WebP。 A video supplies one opening sample. / 视频使用开头一帧。

Install Ollama and download the model before selecting your media. / 先安装 Ollama 并下载本机模型。

```sh
python -m pip install -r requirements.txt
ollama pull qwen3-vl:2b-instruct
python -m scripts.outdoor_monitoring --input ./clip.mp4 --consent
```

## Output | 输出

Read the JSON observation and review conditions. Review uncertain findings in the original file. Conditions outside the sampled view require other evidence. / 查看 JSON 中的观察和待复核项，必要时回看原始素材。未入镜的环境情况请另行核对。

[Privacy and local processing | 隐私和本机处理](PRIVACY.md)
