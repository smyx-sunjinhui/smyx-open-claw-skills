---
name: smyx-driver-head-pose-abnormality-analysis
version: 1.2.1
license: MIT-0
displayName: Recorded Head Direction Review | 驾驶画面头部方向记录复核
description: Review annotated yaw and pitch intervals against camera-calibrated user thresholds. | 按相机标定方向和用户给定的角度范围，复核已标注的头部方向和时长。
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
# Recorded Head Direction Review | 驾驶画面头部方向记录复核

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Review annotated yaw and pitch intervals against camera-calibrated user thresholds.

按相机标定方向和用户给定的角度范围，复核已标注的头部方向和时长。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_driver_head_pose_abnormality_analysis --input ./record.csv --consent --yaw-review-deg 25 --down-review-deg 20 --confirm-paid-cloud
```

Input uses the CSV columns `start_s,end_s,yaw_deg,down_deg` in this order.

CSV 表头按顺序填写 `start_s,end_s,yaw_deg,down_deg`。

每行记录一个姿态稳定区间，yaw_deg 为左右角度，down_deg 向下为正。报告超出所设角度的观察时长。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
