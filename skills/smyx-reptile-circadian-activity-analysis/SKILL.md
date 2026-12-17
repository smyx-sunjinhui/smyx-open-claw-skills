---
name: smyx-reptile-circadian-activity-analysis
version: 1.0.26
license: MIT-0
displayName: Reptile Enclosure Light-Cycle Clip Comparison | 爬宠箱照明时段片段对比
description: Compare image changes between two authorized clips labeled as lights on and lights off. | 对比用户标为开灯与关灯的两份爬宠箱录像中的抽样画面变化。
metadata:
  processing-mode: signed-openapi-review
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      env:
      - SMYX_OPENAPI_ACCESS_KEY
      - SMYX_OPENAPI_SECRET_KEY
    primaryEnv: SMYX_OPENAPI_SECRET_KEY
---
# Reptile Enclosure Light-Cycle Clip Comparison | 爬宠箱照明时段片段对比

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Compare image changes between two authorized clips labeled as lights on and lights off. 对比用户标为开灯与关灯的两份爬宠箱录像中的抽样画面变化。

Use Python 3.11 or newer. Supported formats are MP4, MOV, or AVI. Ask for explicit approval to process the selected local file or files before running. Run from the installed skill directory.

使用 Python 3.11 或更高版本。支持 MP4, MOV, or AVI。 在运行前取得用户对本次所选本机素材的明确同意，从技能安装目录执行。

```sh
python -m pip install -r requirements.txt
python -m scripts.smyx_reptile_circadian_activity_analysis --lights-on ./day.mp4 --lights-off ./night.mp4 --region 10 20 90 90 --consent --confirm-paid-cloud
```

Use a fixed camera with the same framing. The output gives measurable image differences for each clip. Review lighting and camera movement before interpreting long-term activity. 用同一固定机位录制，并截取开灯和关灯时段各一段足够长的录像。报告各时段的画面变化指标。结合多天连续记录复核活动节律。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
