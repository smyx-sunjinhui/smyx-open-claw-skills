---
name: electric-vehicle-detection-analysis
version: 1.0.31
license: MIT-0
displayName: "Electric Bicycle Feature Review | 电助力自行车特征观察"
description: "Review visible electric bicycle components from an authorized view. | 复核授权画面中的车架、蓄电组件或轮毂电机等可见线索。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Electric Bicycle Feature Review | 电助力自行车特征观察

Review visible electric bicycle components from an authorized view. 复核授权画面中的车架、蓄电组件或轮毂电机等可见线索。

## Local use | 本机使用

Install Python 3.11 or newer on macOS or Linux. Choose a file you have permission to use and explicitly approve the current run. / 在 macOS 或 Linux 上使用 Python 3.11 或更新版本，仅处理本次明确授权的本机素材。

The skill accepts local MP4, MOV, AVI and still JPEG, PNG or WebP files. / 支持本机 MP4、MOV、AVI 和静态 JPEG、PNG 或 WebP。 A video supplies one opening sample. / 视频使用开头一帧。

Install Ollama and download the model before selecting your media. / 先安装 Ollama 并下载本机模型。

```sh
python -m pip install -r requirements.txt
ollama pull qwen3-vl:2b-instruct
python -m scripts.electric_vehicle_detection_analysis --input ./clip.mp4 --consent
```

## Output | 输出

Read the JSON observation and review conditions. Review uncertain findings in the original file. Confirm the exact vehicle and legal category from markings or inspection. / 查看 JSON 中的观察和待复核项，必要时回看原始素材。请以车身标识或人工检查确认车型。

[Privacy and local processing | 隐私和本机处理](PRIVACY.md)
