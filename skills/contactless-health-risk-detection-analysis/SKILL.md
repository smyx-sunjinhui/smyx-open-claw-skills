---
name: contactless-health-risk-detection-analysis
version: 1.2.1
license: MIT-0
displayName: Video region quality and change timeline | 视频区域画质与变化时间线
description: Locate exposure and pixel changes in a user-selected video region | 定位所选视频区域的明暗和画面变化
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
# Video region quality and change timeline | 视频区域画质与变化时间线

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected file.

从安装目录使用 Python 3.11 或更高版本运行。读取所选文件前取得用户本次明确同意。

```sh
python3 -m scripts.contactless_health_risk_detection_analysis --input ./clip.mp4 --consent --region 20 15 80 85 --confirm-paid-cloud
```

Install the bundled requirements. Choose a fixed-camera MP4, MOV or AVI. Provide the region as four integer percentages, left, top, right and bottom. The command reads the first 30 seconds at four samples per second.

安装包内依赖。选择固定机位的 MP4、MOV 或 AVI，按左、上、右、下传入区域的整数百分比。命令以每秒 4 帧抽取开头 30 秒。

The timeline reports luminance, dark and bright pixel fractions, and changes between frames. Broad changes in the same direction are labeled separately from localized pixel changes. Reflections, shadows, camera movement and edits can also change pixels. Use the timestamps to review the original.

结果包含亮度、暗部和亮部比例及相邻画面的变化。大范围同向变亮或变暗会单列；反光、阴影、镜头移动和剪辑也会改变像素。请按时间回看原片。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
