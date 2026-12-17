---
name: contactless-vital-signs-monitoring-analysis
version: 1.2.1
license: MIT-0
displayName: Pulse and breathing readings review | 脉搏与呼吸读数复核
description: Summarize already recorded pulse and breathing rates, paired observations and sampling gaps. | 对已记录的脉搏与呼吸读数做范围、配对数量和采样间隔复核。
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
# Pulse and breathing readings review | 脉搏与呼吸读数复核

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Summarize already recorded pulse and breathing rates, paired observations and sampling gaps.

对已记录的脉搏与呼吸读数做范围、配对数量和采样间隔复核。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.contactless_vital_signs_monitoring_analysis --input ./record.csv --consent --max-gap-s 3 --confirm-paid-cloud
```

Input uses the CSV columns `time_s,pulse_bpm,breaths_per_min` in this order.

CSV 表头按顺序填写 `time_s,pulse_bpm,breaths_per_min`。

Enter time in seconds and rates per minute from the confirmed source device or exported measurements. Leave a missing measurement blank. Review source quality and sampling gaps before interpreting differences. 输入使用已确认来源的设备读数或导出表，空白表示缺测。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
