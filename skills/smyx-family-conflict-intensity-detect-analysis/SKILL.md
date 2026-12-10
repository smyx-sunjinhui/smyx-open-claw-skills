---
name: "smyx-family-conflict-intensity-detect-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Audio Loudness Excerpt Review | 对话录音音量片段复核"
description: "Mark intervals where the digital audio level exceeds a selected recording threshold. | 按录音数字电平的自设阈值标记可回听时段。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Audio Loudness Excerpt Review | 对话录音音量片段复核

Mark intervals where the digital audio level exceeds a selected recording threshold.

按录音数字电平的自设阈值标记可回听时段。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected WAV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 WAV 文件。

```sh
python3 -m scripts.smyx_family_conflict_intensity_detect_analysis --input ./record.wav --consent --threshold-dbfs=-22
```

Input uses a 16-bit PCM WAV recording.

Use 16-bit mono PCM at 16 kHz, from 0.5 through 90 seconds. The threshold is RMS dBFS and depends on microphone gain and distance. Use excerpts for playback.

按 0.25 秒窗口测量，连续达到阈值的区间合并。结果用于原录音回听，测量值受麦克风距离和增益影响。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
