---
name: "smyx-sick-poultry-behavior-detect-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Poultry Sound Playback Review | 家禽叫声片段复核"
description: "Mark candidate chicken calls, clucks and crowing sounds in approved local audio. | 在经同意选择的本机录音中标记候选鸡叫、咯叫及啼鸣用于回听。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Poultry Sound Playback Review | 家禽叫声片段复核

Mark candidate chicken calls, clucks and crowing sounds in approved local audio.

在经同意选择的本机录音中标记候选鸡叫、咯叫及啼鸣用于回听。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected WAV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 WAV 文件。

```sh
python3 -m scripts.smyx_sick_poultry_behavior_detect_analysis --input ./record.wav --consent --model ./yamnet.tflite
```

Input uses a 16-bit PCM WAV recording.

Install dependencies from requirements.txt. Provide the [official local YAMNet model](https://storage.googleapis.com/mediapipe-models/audio_classifier/yamnet/float32/1/yamnet.tflite) and 16-bit mono 16 kHz PCM audio lasting 0.5–90 seconds. Output candidates are playback cues.

准备声明的本机模型和单声道录音。输出声音类别及对应回听时点。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
