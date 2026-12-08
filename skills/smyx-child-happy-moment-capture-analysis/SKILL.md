---
name: "smyx-child-happy-moment-capture-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Laughter Playback Excerpts | 笑声片段回听选段"
description: "Mark playable time intervals around audible laughter in a selected recording. | 按本机录音中的候选笑声汇总可回听的片段起止时间。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Laughter Playback Excerpts | 笑声片段回听选段

Mark playable time intervals around audible laughter in a selected recording.

按本机录音中的候选笑声汇总可回听的片段起止时间。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected WAV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 WAV 文件。

```sh
python3 -m scripts.smyx_child_happy_moment_capture_analysis --input ./record.wav --consent --model ./yamnet.tflite
```

Input uses a 16-bit PCM WAV recording.

Install requirements.txt and provide the [official local YAMNet model](https://storage.googleapis.com/mediapipe-models/audio_classifier/yamnet/float32/1/yamnet.tflite). Use 16-bit mono 16 kHz PCM from 0.5 through 90 seconds. Overlapping suggested excerpts are combined.

本机使用固定校验值的音频模型。输出回听时间段，原始录音保留在用户所选位置。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
