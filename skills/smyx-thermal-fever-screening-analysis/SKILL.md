---
name: smyx-thermal-fever-screening-analysis
version: 1.2.1
license: MIT-0
displayName: Thermal Instrument Comparison | 热像与参照读数复核
description: Compare paired Celsius readings from a thermal instrument and a reference instrument to check measurement
  differences. | 对照热像仪与参照仪器的成对摄氏读数，统计测量差值和超出所选允差的记录。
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
# Thermal Instrument Comparison | 热像与参照读数复核

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Compare paired Celsius readings from a thermal instrument and a reference instrument to check measurement differences.

对照热像仪与参照仪器的成对摄氏读数，统计测量差值和超出所选允差的记录。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_thermal_fever_screening_analysis --input ./record.csv --consent --tolerance-c 0.5 --confirm-paid-cloud
```

Input uses the CSV columns `thermal_c,reference_c` in this order.

CSV 表头按顺序填写 `thermal_c,reference_c`。

Use paired instrument measurements in Celsius, with the same measurement protocol throughout the file. Choose a comparison tolerance. Report signed and absolute differences.

使用同一测量流程下成对的摄氏读数。输入允差后汇总有符号差值、绝对差值和超过允差的对数，用于测量记录复核。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
