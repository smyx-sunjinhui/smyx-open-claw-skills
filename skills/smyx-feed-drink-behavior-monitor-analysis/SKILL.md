---
name: smyx-feed-drink-behavior-monitor-analysis
version: 1.0.11
license: MIT-0
displayName: Farm Animal Feeder and Drinker View | 畜禽采食饮水位置观察
description: Review visible poultry or livestock at a selected feeding or drinking container. | 复核选定采食器或饮水器附近的畜禽画面。
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Farm Animal Feeder and Drinker View | 畜禽采食饮水位置观察

Review visible poultry or livestock at a selected feeding or drinking container. 复核选定采食器或饮水器附近的畜禽画面。

Use Python 3.11 or newer and one of the supported formats, JPEG, PNG, WebP, MP4, MOV, AVI. Install Ollama and the model before selecting media. Obtain explicit approval to read the selected files. Run the command from the installed skill directory.

使用 Python 3.11 或更高版本，支持 JPEG, PNG, WebP, MP4, MOV, AVI。 选片前安装 Ollama 和模型。 读取所选素材前先取得本次明确同意，从技能安装目录运行。

```sh
python -m pip install -r requirements.txt
ollama pull qwen3-vl:2b-instruct
python -m scripts.smyx_feed_drink_behavior_monitor_analysis --input ./clip.mp4 --consent
```

Check head contact and swallowing in the original recording before measuring intake. 采食量和饮水量需结合原视频与实测，重点复核嘴部接触及吞咽。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
