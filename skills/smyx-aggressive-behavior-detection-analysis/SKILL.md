---
name: smyx-aggressive-behavior-detection-analysis
version: "1.2.2"
license: MIT-0
displayName: Goat head spacing in a photograph | 照片中山羊头部间距复核
description: Measure image-plane spacing between two visible goat heads in individually selected regions | 测量照片中两只山羊可见头部在画面上的相对间距
metadata:
  processing-mode: signed-openapi-review
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins:
      - python3
      env:
      - SMYX_OPENAPI_ACCESS_KEY
      - SMYX_OPENAPI_SECRET_KEY
    primaryEnv: SMYX_OPENAPI_SECRET_KEY
---
# Goat head spacing in a photograph | 照片中山羊头部间距复核

## 首次试用 | First run

在解压目录使用 Python 3.11+，运行 python3 -IB start.py --lang zh。Windows 可用 Start.cmd，macOS 可用 Start.command，Linux 可用 sh start.sh。通用测试素材，仅检查文件格式和尺寸或时长，不执行模型分析。样例不需要账号，不占额度。每位用户有 10 次免费额度。用前请核对 OpenAPI 账号余额和数据范围，超出免费额度按账号规则计费。

Run python3 -IB start.py --lang en from the extracted folder with Python 3.11+. On Windows use Start.cmd, on macOS Start.command and on Linux sh start.sh. Generic test media. Check format and dimensions or duration only. No model inference. The included example needs no account and uses no credits. Each user gets 10 free uses. Check your OpenAPI balance and the data to be sent before each run. Account rates apply after the free allowance.

试用指令示例 · 帮我试用「照片中山羊头部间距复核」。只运行随包样例并用中文解释结果和限制。需要我的文件、安装依赖或使用云额度前，逐项征得我的同意。

Example request · Try Goat head spacing in a photograph using only its bundled example. Explain the result and its limits in English. Ask me first before opening my files, installing anything or using cloud credits.

正式使用前运行 python3 start.py --check。需要安装依赖时，经同意后运行 python3 start.py --setup。仅在本次明确授权后使用 python3 start.py --run，逐项核对参数、文件及云端用量。请勿在聊天中提供密钥。

Before live use, check dependencies with python3 start.py --check. Install them only with permission via python3 start.py --setup. Use python3 start.py --run interactively and confirm parameters, file access and cloud use each time. Keep secrets out of chat.


## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Run with Python 3.11 or later from the installation directory after obtaining explicit approval to read the selected files.

从安装目录使用 Python 3.11 或更高版本运行。读取所选文件前，取得用户本次明确同意。

```sh
python3 -m scripts.smyx_aggressive_behavior_detection_analysis --input ./herd.jpg --region 10,20,55,85 --second 50,15,90,90 --near-pct 15 --model ./end2end.onnx --consent --confirm-paid-cloud
```

Install the bundled requirements. From the [official OpenMMLab RTMPose AP-10K archive](https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/onnx_sdk/rtmpose-m_simcc-ap10k_pt-aic-coco_210e-256x256-7a041aa1_20230206.zip), extract only `end2end.onnx`. The command verifies its checksum. Select one local photo with two clearly visible goats, using one rectangular region around each animal. Use integer coordinates from the displayed image in the order left,top,right,bottom.

安装包内依赖。从上述官方归档单独解压 `end2end.onnx`，命令会校验文件。选择一张能看清两只山羊的本机照片，分别框选两只动物。按显示方向填写左、上、右、下的整数百分比。

The result uses the midpoint between the two visible eyes on each animal. The distance and the threshold are percentages of the image width. When either head cannot be localized reliably, the result is unclear. A short image-plane distance can occur when animals are at different depths. Use the result to review the marked photograph.

分别取每只动物两只可见眼睛的中点，距离和阈值均按画面宽度的百分比计。任一头部定位不可靠时，结果标为不清楚。处在不同纵深的动物也可能在同一张照片中显得接近。请回看标注照片核实。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
