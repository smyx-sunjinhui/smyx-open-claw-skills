---
name: risk-analysis
version: 1.2.2
license: MIT-0
displayName: Single-person marked-zone dwell review | 指定区域单人停留时长复核
description: Measure continuous visible occupancy of a manually marked region in an authorized fixed-view clip |
  复核固定镜头视频中单人在用户所标区域的可见连续停留时长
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
# Single-person marked-zone dwell review | 指定区域单人停留时长复核

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Measure continuous visible occupancy of a manually marked region in an authorized fixed-view clip

复核固定镜头视频中单人在用户所标区域的可见连续停留时长

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected MP4 file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 MP4 文件。

```sh
python3 -m scripts.risk_analysis --input ./record.mp4 --consent --model ./pose_landmarker_lite.task --region 29,35,74,80 --min-seconds 0.75 --confirm-paid-cloud
```

Choose a local video clip.

Select one fixed view and mark the interior of the area in image percentages. Coordinates are left, top, right, bottom. Review the first 12 seconds at four samples per second. Frames with obscured hips or multiple visible poses break a measured interval. The result gives first and last observed timestamps and measured dwell duration. Install the pinned runtime with `python3 -m pip install -r requirements.txt` and prepare the [Pose Landmarker Lite model](https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/1/pose_landmarker_lite.task), SHA-256 `59929e1d1ee95287735ddd833b19cf4ac46d29bc7afddbbf6753c459690d574a`.

使用固定镜头，在图像上按左、上、右、下百分比标出区域。工具检查前 12 秒，每秒最多 4 帧，髋部遮挡或多人出现会中断计时。结果记录首次和末次可见时点及两者间的持续时间，供人工回看。先安装依赖，再准备上面的本机模型。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
