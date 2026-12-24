---
name: "smyx-farrowing-hatching-monitoring-analysis"
version: "1.1.1"
license: "Apache-2.0"
displayName: "Livestock and Poultry Birth Scene Review | 畜禽新生场景回看"
description: "Review a farm clip for visible newborn animals and their position within the camera's view. | 回看农场片段中可见的新生畜禽及其在镜头范围内的位置。"
metadata:
  processing-mode: signed-openapi-video
  retention-policy: default-discard-one-month-max
---

# Livestock and Poultry Birth Scene Review | 畜禽新生场景回看

## 首次试用 | First run

在解压目录使用 Python 3.11+，运行 python3 -IB start.py --lang zh。Windows 可用 Start.cmd，macOS 可用 Start.command，Linux 可用 sh start.sh。通用测试素材，仅检查文件格式和尺寸或时长，不执行模型分析。样例不需要账号，不占额度。每位用户有 10 次免费额度。用前请核对 OpenAPI 账号余额和数据范围，超出免费额度按账号规则计费。

Run python3 -IB start.py --lang en from the extracted folder with Python 3.11+. On Windows use Start.cmd, on macOS Start.command and on Linux sh start.sh. Generic test media. Check format and dimensions or duration only. No model inference. The included example needs no account and uses no credits. Each user gets 10 free uses. Check your OpenAPI balance and the data to be sent before each run. Account rates apply after the free allowance.

试用指令示例 · 帮我试用「畜禽新生场景回看」。只运行随包样例并用中文解释结果和限制。需要我的文件、安装依赖或使用云额度前，逐项征得我的同意。

Example request · Try Livestock and Poultry Birth Scene Review using only its bundled example. Explain the result and its limits in English. Ask me first before opening my files, installing anything or using cloud credits.

正式使用前运行 python3 start.py --check。需要安装依赖时，经同意后运行 python3 start.py --setup。仅在本次明确授权后使用 python3 start.py --run，逐项核对参数、文件及云端用量。请勿在聊天中提供密钥。

Before live use, check dependencies with python3 start.py --check. Install them only with permission via python3 start.py --setup. Use python3 start.py --run interactively and confirm parameters, file access and cloud use each time. Keep secrets out of chat.


Use a wide and stable shot of the pen or incubator. Describe visible newborn animals and location within the shot, taking any occlusion into account. Check the rest of the scene separately.

使用覆盖栏舍或孵化器的稳定机位。记录画面内可见的新生动物及其位置，注明遮挡。镜头外的情况需人工确认。

Run from the installed skill folder with Python 3.9 or later. Use a Life Emergence OpenAPI account and set `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` in the command environment. Inform the user which clip will be sent and get their explicit approval for the transfer. Use an MP4 of 3–60 seconds, up to 20 MiB.

在安装目录使用 Python 3.9 或更新版本运行。在命令环境设置生命涌现 OpenAPI 账号的 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。说明要传输的片段，经用户明确同意后提交。支持 3 至 60 秒、不超过 20 MiB 的 MP4。

```sh
python -m scripts.smyx_farrowing_hatching_monitoring_analysis --input ./clip.mp4 --consent
```

The result contains two text fields, `观察` for visible evidence and `待核实` for limits or details to review. [Privacy and data handling](PRIVACY.md)

结果包含「观察」与「待核实」两个文本字段，分别记录可见证据及需要复核的事项。 [隐私和数据处理](PRIVACY.md)
