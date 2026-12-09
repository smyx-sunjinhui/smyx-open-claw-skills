---
name: "smyx-vocal-emotion-classification-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Laughter and Crying Sound Review | 笑声和哭声片段复核"
description: "Locate candidate laughter, crying and infant crying sounds in an approved audio file for playback review. | 在经授权的音频中标记候选笑声、哭声及婴儿哭声的时间点，供回听核对。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Laughter and Crying Sound Review | 笑声和哭声片段复核

Locate candidate laughter, crying and infant crying sounds in an approved audio file for playback review.

在经授权的音频中标记候选笑声、哭声及婴儿哭声的时间点，供回听核对。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected WAV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 WAV 文件。

```sh
python3 -m scripts.smyx_vocal_emotion_classification_analysis --input ./record.wav --consent --model ./yamnet.tflite
```

Input uses a 16-bit PCM WAV recording.

Install the pinned dependency with `python3 -m pip install -r requirements.txt`. Obtain the [Google AI Edge YAMNet model](https://storage.googleapis.com/mediapipe-models/audio_classifier/yamnet/float32/1/yamnet.tflite) separately. Choose 0.5–90 seconds of 16 kHz mono audio. Use time marks to review the original sound.

将公开模型另行放到本机。选用 0.5–90 秒的 16 kHz 单声道录音。结果是声音类别和候选时间点，供回听。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
