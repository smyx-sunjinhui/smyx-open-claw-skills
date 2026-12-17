---
name: fall-detection-image-analysis
version: 1.2.1
license: MIT-0
displayName: Floor-level Torso Posture Review | 单帧躯干角度与地面位置复核
description: Review visible torso angle and approximate image position against a user-marked floor reference. |
  将单帧可见躯干的角度和位置与用户标记的地面参考线对比，供核对画面。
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
# Floor-level Torso Posture Review | 单帧躯干角度与地面位置复核

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Review visible torso angle and approximate image position against a user-marked floor reference.

将单帧可见躯干的角度和位置与用户标记的地面参考线对比，供核对画面。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected JPG file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 JPG 文件。

Install dependencies with `python3 -m pip install -r requirements.txt`. Use the [official Pose Landmarker Lite model](https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/1/pose_landmarker_lite.task) from a local path.

选择一位完整可见的对象。地面参考线取人物所在平面的可见落地位置。摄像机倾斜、透视或床面等需要人工核对。

```sh
python3 -m scripts.fall_detection_image_analysis --input ./record.jpg --consent --model ./pose.task --floor-y-percent 87 --confirm-paid-cloud
```

Choose a single JPEG or PNG.

使用 JPG 或 PNG，选择能清楚看见人物肩和髋的正面或侧面图片。将画面等比例放入正方形后填写地面参考线纵坐标百分比。结果来自单帧观察。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
