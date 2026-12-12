---
name: "smyx-child-emotion-recognition-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Recording sound-level intervals | 录音声音时段复核"
description: "Index sustained audible intervals using a selected recording-level threshold | 按所选录音电平标出持续有声时段"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Recording sound-level intervals | 录音声音时段复核

Run with Python 3.11 or later from the installation directory after obtaining explicit approval to read the selected files.

从安装目录使用 Python 3.11 或更高版本运行。读取所选文件前，取得用户本次明确同意。

```sh
python3 -m scripts.smyx_child_emotion_recognition_analysis --input ./recording.wav --threshold-db -32 --min-seconds 0.12 --consent
```

Choose an authorized mono or stereo 16-bit PCM WAV at 8–48 kHz, up to 90 seconds. Use a threshold between -70 and -3 dBFS, and review time ranges in the original recording. A gap of up to 80 milliseconds between above-threshold windows is combined into the same interval. Set a minimum duration from 0.04 to 5 seconds.

使用已授权的单声道或双声道 16 位 PCM WAV，采样率 8 至 48 kHz，最长 90 秒。阈值取 -70 至 -3 dBFS。超过阈值的区间若间隔不超过 80 毫秒，会合为同一段。最短时长可设 0.04 至 5 秒，请按结果时点试听原录音。

The result measures digital recording level and timestamps. Background sounds and recording gain affect the result. The timeline does not identify speakers or label emotion.

结果包含录音电平和时点。环境声及录音增益会影响结果，不识别说话者，也不标注情绪。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
