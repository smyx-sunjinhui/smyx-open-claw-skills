---
name: visual-qa-analysis
version: 1.0.28
license: MIT-0
displayName: "Visual Question Review | 限定问题的画面问答"
description: "Answer a selected question about the visible subject, setting or visibility. | 按所选问题输出主体、环境或清晰度的可见线索。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Visual Question Review | 限定问题的画面问答

Answer a selected question about the visible subject, setting or visibility. 按所选问题输出主体、环境或清晰度的可见线索。

## Local use | 本机使用

Install Python 3.11 or newer on macOS or Linux. Choose a file you have permission to use and explicitly approve the current run. / 在 macOS 或 Linux 上使用 Python 3.11 或更新版本，仅处理本次明确授权的本机素材。

The skill accepts local MP4, MOV, AVI and still JPEG, PNG or WebP files. / 支持本机 MP4、MOV、AVI 和静态 JPEG、PNG 或 WebP。 A video supplies one opening sample. / 视频使用开头一帧。

Install Ollama and download the model before selecting your media. / 先安装 Ollama 并下载本机模型。

Use `--question subject`, `setting`, or `visibility`. / 可以通过 `--question` 选择主体、环境或画面可见度。

```sh
python -m pip install -r requirements.txt
ollama pull qwen3-vl:2b-instruct
python -m scripts.visual_qa_analysis --input ./clip.mp4 --consent --question subject
```

## Output | 输出

Read the JSON observation and review conditions. Review uncertain findings in the original file. Only the supplied frames are included. / 查看 JSON 中的观察和待复核项，必要时回看原始素材。结果仅覆盖所选抽样画面。

[Privacy and local processing | 隐私和本机处理](PRIVACY.md)
