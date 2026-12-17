---
name: stroke-risk-screening-analysis
version: 1.2.1
license: MIT-0
displayName: Visible mouth movement timeline | 可见嘴部动作时间线
description: Measure relative mouth width and opening over time in an authorized fixed-view recording | 在授权的固定机位片段中记录相对嘴宽和张口幅度随时间的变化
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
# Visible mouth movement timeline | 可见嘴部动作时间线

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected recording. Install the bundled requirements and save the official [MediaPipe Face Landmarker v1 model](https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task) locally.

从安装目录使用 Python 3.11 或更高版本运行。读取录像前取得用户本次明确同意。安装包内依赖，将上述官方模型下载到本机。

```sh
python3 -m scripts.stroke_risk_screening_analysis --input ./clip.mp4 --model ./face_landmarker.task --consent --confirm-paid-cloud
```

Choose one continuous frontal shot of the same consenting adult with a clear view of both eyes and the mouth. Choose MP4, MOV or AVI. The command samples the first 12 seconds at 4 frames per second. Close framing and even lighting improve preview quality.

选择同一位已授权成人的单人正面连续录像，两眼和嘴部需清晰可见。支持 MP4、MOV 或 AVI，命令每秒抽 4 帧，最长采样开头 12 秒。建议近景、光照均匀。

The output reports relative mouth width and opening as percentages of the outer-eye distance. It marks unusable frames and records the time of the first usable reference. These measurements support visual review of a recording. They do not assess a condition or the need for care.

输出含嘴宽及张口幅度，以相对于两外眼角距离的百分比表示，并标记不可用帧和首个可用参照时点。结果用于回看可见动作，不用于评估疾病或决定是否就医。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
