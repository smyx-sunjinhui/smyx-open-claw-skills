---
name: elderly-fall-detection-analysis
version: 1.2.1
license: MIT-0
displayName: Floor-Level Posture Sequence Review | 向下移动后的近地体位复核
description: Mark a candidate downward torso movement and measure how long a floor-level posture remains visible.
  | 标记候选躯干向下移动，并测量此后连续可见的近地体位时长。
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
# Floor-Level Posture Sequence Review | 向下移动后的近地体位复核

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Mark a candidate downward torso movement and measure how long a floor-level posture remains visible.

标记候选躯干向下移动，并测量此后连续可见的近地体位时长。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected MP4 file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 MP4 文件。

```sh
python3 -m scripts.elderly_fall_detection_analysis --input ./record.mp4 --consent --model ./pose.task --floor-y-percent 70 --confirm-paid-cloud
```

Choose a local video clip.

Install `ffmpeg` and the pinned requirements, and use the [official Pose Landmarker Lite model](https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/1/pose_landmarker_lite.task). Select a stable clip of one fully visible person and provide the ground-line Y percentage in the square letterboxed frame.

由用户安装 ffmpeg 和 requirements.txt 依赖，并将官方模型保存到本机。查看固定机位画面的前 12 秒，标出候选时点及连续可见区间。遮挡、体位变化或片段结束即停止计算。用于回看已经拍摄的片段。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
