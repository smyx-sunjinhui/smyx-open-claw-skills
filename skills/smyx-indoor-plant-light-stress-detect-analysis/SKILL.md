---
name: smyx-indoor-plant-light-stress-detect-analysis
version: 1.0.14
license: MIT-0
displayName: "Plant Illumination Review | 室内植物光照画面观察"
description: "Review shadows, glare and uneven illumination around visible plants. | 复核植物附近可见的阴影、反光与明暗分布。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Plant Illumination Review | 室内植物光照画面观察

Review shadows, glare and uneven illumination around visible plants. 复核植物附近可见的阴影、反光与明暗分布。

## Local use | 本机使用

Install Python 3.11 or newer on macOS or Linux. Choose a file you have permission to use and explicitly approve the current run. / 在 macOS 或 Linux 上使用 Python 3.11 或更新版本，仅处理本次明确授权的本机素材。

The skill accepts local MP4, MOV, AVI and still JPEG, PNG or WebP files. / 支持本机 MP4、MOV、AVI 和静态 JPEG、PNG 或 WebP。 A video supplies one opening sample. / 视频使用开头一帧。

Install Ollama and download the model before selecting your media. / 先安装 Ollama 并下载本机模型。

```sh
python -m pip install -r requirements.txt
ollama pull qwen3-vl:2b-instruct
python -m scripts.smyx_indoor_plant_light_stress_detect_analysis --input ./clip.mp4 --consent
```

## Output | 输出

Read the JSON observation and review conditions. Review uncertain findings in the original file. Determine light intensity or duration with a meter or time log. / 查看 JSON 中的观察和待复核项，必要时回看原始素材。光照强度或时长需用传感器或连续记录核对。

[Privacy and local processing | 隐私和本机处理](PRIVACY.md)
