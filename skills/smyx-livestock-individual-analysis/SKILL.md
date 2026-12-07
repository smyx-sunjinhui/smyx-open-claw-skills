---
name: smyx-livestock-individual-analysis
version: 1.0.23
license: MIT-0
displayName: "Selected Livestock Outline Review | 畜禽个体区域轮廓观察"
description: "Review a livestock outline inside a user-selected region. | 复核所选画面区域中的畜禽个体轮廓。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Selected Livestock Outline Review | 畜禽个体区域轮廓观察

Review a livestock outline inside a user-selected region. 复核所选画面区域中的畜禽个体轮廓。

## Local use | 本机使用

Install Python 3.11 or newer on macOS or Linux. Choose a file you have permission to use and explicitly approve the current run. / 在 macOS 或 Linux 上使用 Python 3.11 或更新版本，仅处理本次明确授权的本机素材。

The skill accepts local MP4, MOV, AVI and still JPEG, PNG or WebP files. / 支持本机 MP4、MOV、AVI 和静态 JPEG、PNG 或 WebP。 A video supplies one opening sample. / 视频使用开头一帧。

Set `--region LEFT TOP RIGHT BOTTOM` to four percentages of the supplied frame. / 用四个百分数指定区域的左、上、右、下边界。

Install Ollama and download the model before selecting your media. / 先安装 Ollama 并下载本机模型。

```sh
python -m pip install -r requirements.txt
ollama pull qwen3-vl:2b-instruct
python -m scripts.smyx_livestock_individual_analysis --input ./clip.mp4 --consent --region 0 0 100 100
```

## Output | 输出

Read the JSON observation and review conditions. Review uncertain findings in the original file. Select separate regions to review foreground and background animals individually. / 查看 JSON 中的观察和待复核项，必要时回看原始素材。分别选取前景和背景区域，逐一核对轮廓。

[Privacy and local processing | 隐私和本机处理](PRIVACY.md)
