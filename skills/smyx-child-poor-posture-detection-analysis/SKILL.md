---
name: smyx-child-poor-posture-detection-analysis
version: 1.2.1
license: MIT-0
displayName: Seated Torso Angle Review | 已选坐姿区间躯干倾角复核
description: Mark visible torso lean in a user-confirmed seated window of a fixed-camera clip. | 在用户选定的坐姿片段中找出超过自设倾角的可见帧。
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
# Seated Torso Angle Review | 已选坐姿区间躯干倾角复核

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Mark visible torso lean in a user-confirmed seated window of a fixed-camera clip.

在用户选定的坐姿片段中找出超过自设倾角的可见帧。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected MP4 file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 MP4 文件。

```sh
python3 -m scripts.smyx_child_poor_posture_detection_analysis --input ./record.mp4 --consent --model ./pose.task --start-s 0 --end-s 1.25 --min-lean-deg 20 --confirm-paid-cloud
```

Choose a local video clip.

Install ffmpeg and dependencies from requirements.txt. Supply the [official local Pose Landmarker Lite model](https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/1/pose_landmarker_lite.task). Choose the time range from the first 12 seconds and a lean threshold relative to the image vertical.

选定固定机位中已确认的坐姿时段和相对画面垂直线的阈值。遮挡时只统计能辨认的躯干帧。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
