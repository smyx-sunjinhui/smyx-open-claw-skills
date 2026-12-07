---
name: video-search-analysis
version: 1.0.27
license: MIT-0
displayName: "Clip Subject Search | 短视频主体检索"
description: "Locate sampled windows where a requested subject can be seen in a selected clip. | 在选定短片的抽样窗口中检索可见主体。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Clip Subject Search | 短视频主体检索

Locate sampled windows where a requested subject can be seen in a selected clip. 在选定短片的抽样窗口中检索可见主体。

## Local use | 本机使用

Install Python 3.11 or newer on macOS or Linux. Choose a file you have permission to use and explicitly approve the current run. / 在 macOS 或 Linux 上使用 Python 3.11 或更新版本，仅处理本次明确授权的本机素材。

The skill accepts local MP4, MOV, or AVI. / 支持本机 MP4、MOV、AVI。 The video path uses up to four samples near the start. / 视频最多使用片段开头的四个抽样帧。

Install Ollama and download the model before selecting your media. / 先安装 Ollama 并下载本机模型。

Use `--question animal`, `plant`, `person`, or `vehicle`. / 可以通过 `--question` 选择动物、植物、人物或交通工具。

```sh
python -m pip install -r requirements.txt
ollama pull qwen3-vl:2b-instruct
python -m scripts.video_search_analysis --input ./clip.mp4 --consent --question animal
```

## Output | 输出

Read the JSON observation and review conditions. Review uncertain findings in the original file. Read the returned window offsets and review the original clip. The start is a nominal sampling offset. / 查看 JSON 中的观察和待复核项，必要时回看原始素材。根据返回的窗口起点回看原片，起点为抽样偏移。

[Privacy and local processing | 隐私和本机处理](PRIVACY.md)
