---
name: custom-timelapse-analysis
version: 1.0.29
license: MIT-0
displayName: "Local Clip Change Timeline | 时光相册片段变化时间线"
description: "Compare image changes among sampled windows in a selected clip to help choose footage for an album. | 比较所选视频的抽样画面变化，辅助挑选时光相册片段。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Local Clip Change Timeline | 时光相册片段变化时间线

Choose an authorized MP4, MOV or AVI file up to 200 MiB, then approve this run. Use Python 3.11 or newer on macOS or Linux. / 请选择有权使用的本机 MP4、MOV 或 AVI 文件，最大 200 MiB，并确认同意本次处理。在 macOS 或 Linux 上使用 Python 3.11 或更新版本。

```sh
python -m pip install -r requirements.txt
python -m scripts.custom_timelapse --input ./clip.mp4 --consent
```

The skill samples up to four windows beginning near the start of the clip. Each JSON entry contains a nominal window start in seconds and a normalized brightness difference from the previous sample. The first sample has a null difference. Review the original clip before selecting excerpts. / 技能在片段开头最多抽样四个窗口。JSON 返回每个窗口的起点和相对于上一个样本的画面亮度变化量。第一个样本的变化值为空。选择片段前请回看原片。

[Privacy and local processing | 隐私和本机处理](PRIVACY.md)
