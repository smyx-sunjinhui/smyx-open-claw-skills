---
name: "smyx-turtle-pneumonia-symptom-detection-analysis"
version: "1.2.1"
license: "Apache-2.0"
displayName: "Aquatic Turtle Surface Activity Review | 水龟水面及头部动作复核"
description: "Review an aquatic turtle clip for position near the water surface and visible head movement. | 在水龟片段中复核水面位置和可见头部动作。"
metadata:
  processing-mode: signed-openapi-video
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
      env: [SMYX_OPENAPI_ACCESS_KEY, SMYX_OPENAPI_SECRET_KEY]
    primaryEnv: SMYX_OPENAPI_SECRET_KEY
---

# Aquatic Turtle Surface Activity Review | 水龟水面及头部动作复核

## 首次试用 | First run

在解压目录使用 Python 3.11+，运行 python3 -IB start.py --lang zh。Windows 可用 Start.cmd，macOS 可用 Start.command，Linux 可用 sh start.sh。通用测试素材，仅检查文件格式和尺寸或时长，不执行模型分析。样例不需要账号，不占额度。每位用户有 10 次免费额度。用前请核对 OpenAPI 账号余额和数据范围，超出免费额度按账号规则计费。

Run python3 -IB start.py --lang en from the extracted folder with Python 3.11+. On Windows use Start.cmd, on macOS Start.command and on Linux sh start.sh. Generic test media. Check format and dimensions or duration only. No model inference. The included example needs no account and uses no credits. Each user gets 10 free uses. Check your OpenAPI balance and the data to be sent before each run. Account rates apply after the free allowance.

试用指令示例 · 帮我试用「水龟水面及头部动作复核」。只运行随包样例并用中文解释结果和限制。需要我的文件、安装依赖或使用云额度前，逐项征得我的同意。

Example request · Try Aquatic Turtle Surface Activity Review using only its bundled example. Explain the result and its limits in English. Ask me first before opening my files, installing anything or using cloud credits.

正式使用前运行 python3 start.py --check。需要安装依赖时，经同意后运行 python3 start.py --setup。仅在本次明确授权后使用 python3 start.py --run，逐项核对参数、文件及云端用量。请勿在聊天中提供密钥。

Before live use, check dependencies with python3 start.py --check. Install them only with permission via python3 start.py --setup. Use python3 start.py --run interactively and confirm parameters, file access and cloud use each time. Keep secrets out of chat.


Frame the waterline and the turtle together. Record visible orientation and position. Reflections and missing underwater angles can limit interpretation.

让水线与龟体同框，记录画面里的朝向和位置。注意水面反光及水下角度缺失对观察的影响。

Run from the installation directory with Python 3.9 or newer. Set `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for a Life Emergence OpenAPI account. Ask for consent to upload the selected MP4 for this analysis. Use a 3–60 second MP4 up to 20 MiB. Requests consume the account's OpenAPI analysis quota.

在安装目录使用 Python 3.9 或更新版本运行。通过环境变量 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY` 设置生命涌现 OpenAPI 账号。取得用户对本次上传的明确同意后再提交。支持 3 至 60 秒且不超过 20 MiB 的 MP4，分析使用账号额度。

```sh
python3 -m scripts.smyx_turtle_pneumonia_symptom_detection_analysis --input ./clip.mp4 --consent
```

Read the visible evidence in `观察` and any missing evidence in `待核实`. [Privacy and data handling](PRIVACY.md)

从「观察」查看可见证据，从「待核实」查看需要进一步复核的内容。 [隐私和数据处理](PRIVACY.md)
