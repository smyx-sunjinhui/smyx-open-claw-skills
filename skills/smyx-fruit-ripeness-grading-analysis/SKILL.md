---
name: smyx-fruit-ripeness-grading-analysis
version: 1.0.26
license: MIT-0
displayName: "Fruit Color Cue Review | 果实外观颜色复核"
description: "Record visible fruit surface colors for manual grading. | 记录可见果皮颜色，供人工分级参考。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Fruit Color Cue Review | 果实外观颜色复核

Record visible fruit surface colors for manual grading. 记录可见果皮颜色，供人工分级参考。

## Local use | 本机使用

Install Python 3.11 or newer on macOS or Linux. Choose a file you have permission to use and explicitly approve the current run. / 在 macOS 或 Linux 上使用 Python 3.11 或更新版本，仅处理本次明确授权的本机素材。

The skill accepts local MP4, MOV, AVI and still JPEG, PNG or WebP files. / 支持本机 MP4、MOV、AVI 和静态 JPEG、PNG 或 WebP。 The video path uses up to four samples near the start. / 视频最多使用片段开头的四个抽样帧。

Install Ollama and download the model before selecting your media. / 先安装 Ollama 并下载本机模型。

```sh
python -m pip install -r requirements.txt
ollama pull qwen3-vl:2b-instruct
python -m scripts.smyx_fruit_ripeness_grading_analysis --input ./clip.mp4 --consent
```

## Output | 输出

Read the JSON observation and review conditions. Review uncertain findings in the original file. Cultivar, harvest maturity and measurement need manual reference. / 查看 JSON 中的观察和待复核项，必要时回看原始素材。品种、采收成熟度和定量指标请另行核对。

[Privacy and local processing | 隐私和本机处理](PRIVACY.md)
