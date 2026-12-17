---
name: smyx-child-window-climbing-detection-analysis
version: 1.2.2
license: MIT-0
displayName: Marked-ledge upward movement review | 窗沿或台沿附近上移动作复核
description: Locate visible upward hip and ankle movement with a wrist near a user-marked ledge | 在用户标记窗沿或台沿的短片中定位手腕靠近、髋部和脚踝同步上移的候选时点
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
# Marked-ledge upward movement review | 窗沿或台沿附近上移动作复核

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Locate visible upward hip and ankle movement with a wrist near a user-marked ledge

在用户标记窗沿或台沿的短片中定位手腕靠近、髋部和脚踝同步上移的候选时点

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected MP4 file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 MP4 文件。

```sh
python3 -m scripts.smyx_child_window_climbing_detection_analysis --input ./record.mp4 --consent --model ./pose_landmarker_lite.task --region 39,12,58,59 --confirm-paid-cloud
```

Choose a local video clip.

Use a fixed camera view with one person and the entire marked edge visible. Mark a narrow region around the sill or ledge in image percentages. Coordinates are left, top, right, bottom. The tool samples up to 12 seconds at eight frames per second and reports a candidate timestamp with measured shifts relative to the image. Inspect the original frame to confirm physical contact. Use `python3 -m pip install -r requirements.txt` and prepare the [Pose Landmarker Lite model](https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/1/pose_landmarker_lite.task), SHA-256 `59929e1d1ee95287735ddd833b19cf4ac46d29bc7afddbbf6753c459690d574a`.

使用固定镜头，让单人及窗沿或台沿同时清晰入镜。按左、上、右、下百分比框选沿口附近区域。工具检查前 12 秒，每秒最多 8 帧，返回手腕靠近且髋部和脚踝上移的时刻，同时记录画面位移。请回看原片核实实际接触。此功能用于选段后人工回看。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
