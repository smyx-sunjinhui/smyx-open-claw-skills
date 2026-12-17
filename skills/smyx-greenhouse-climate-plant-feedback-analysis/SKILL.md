---
name: smyx-greenhouse-climate-plant-feedback-analysis
version: 1.2.1
license: MIT-0
displayName: Greenhouse Climate Reading Review | 温室温湿度读数复核
description: Flag logged temperature and humidity samples outside operator-selected bands. | 用操作方给出的范围标记温室温湿度记录中超出范围的取样点。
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
# Greenhouse Climate Reading Review | 温室温湿度读数复核

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Flag logged temperature and humidity samples outside operator-selected bands.

用操作方给出的范围标记温室温湿度记录中超出范围的取样点。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_greenhouse_climate_plant_feedback_analysis --input ./record.csv --consent --temp-low 18 --temp-high 27 --rh-low 60 --rh-high 90 --confirm-paid-cloud
```

Input uses the CSV columns `elapsed_min,temperature_c,relative_humidity_pct` in this order.

CSV 表头按顺序填写 `elapsed_min,temperature_c,relative_humidity_pct`。

按分钟、摄氏度和百分比录入，温湿度范围由使用者设置。结果以实际采样点为单位。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
