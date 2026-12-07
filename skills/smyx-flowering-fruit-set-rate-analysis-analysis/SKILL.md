---
name: smyx-flowering-fruit-set-rate-analysis-analysis
version: 1.0.27
license: MIT-0
displayName: "Visible Flower and Fruit Set Review | 开花与坐果画面复核"
description: "Identify visible flowers and attached young fruit. | 复核同株画面可见花朵与幼果。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Visible Flower and Fruit Set Review | 开花与坐果画面复核

Identify visible flowers and attached young fruit. 复核同株画面可见花朵与幼果。

## Local use | 本机使用

Install Python 3.11 or newer on macOS or Linux. Choose a file you have permission to use and explicitly approve the current run. / 在 macOS 或 Linux 上使用 Python 3.11 或更新版本，仅处理本次明确授权的本机素材。

The skill accepts local MP4, MOV, AVI and still JPEG, PNG or WebP files. / 支持本机 MP4、MOV、AVI 和静态 JPEG、PNG 或 WebP。 The video path uses up to four samples near the start. / 视频最多使用片段开头的四个抽样帧。

Install Ollama and download the model before selecting your media. / 先安装 Ollama 并下载本机模型。

```sh
python -m pip install -r requirements.txt
ollama pull qwen3-vl:2b-instruct
python -m scripts.smyx_flowering_fruit_set_rate_analysis_analysis --input ./clip.mp4 --consent
```

## Output | 输出

Read the JSON observation and review conditions. Review uncertain findings in the original file. A meaningful fruit-set percentage needs time-linked counts for the same flowers. / 查看 JSON 中的观察和待复核项，必要时回看原始素材。坐果比例需要同一批花的连续计数记录。

[Privacy and local processing | 隐私和本机处理](PRIVACY.md)
