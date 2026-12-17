---
name: smyx-seed-germination-rate-prediction-analysis
version: 1.0.15
license: MIT-0
displayName: Observed Seed Germination | 种子发芽计数与观察比例
description: Calculate the observed germination percentage for a measured cohort. | 根据同一批种子的分日累计计数计算实测发芽比例。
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
# Observed Seed Germination | 种子发芽计数与观察比例

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Calculate the observed germination percentage for a measured cohort. 根据同一批种子的分日累计计数计算实测发芽比例。

Use Python 3.11 or newer and one of the supported formats, UTF-8 CSV. Obtain explicit approval to read the selected files. Run the command from the installed skill directory.

使用 Python 3.11 或更高版本，支持 UTF-8 CSV。 读取所选素材前先取得本次明确同意，从技能安装目录运行。

```sh
python -m pip install -r requirements.txt
python -m scripts.smyx_seed_germination_rate_prediction_analysis --input ./germination.csv --consent --confirm-paid-cloud
```

CSV columns in order are `day,total_seeds,germinated_count`. Use the same batch size throughout the series. CSV 表头依次为 `day,total_seeds,germinated_count`。同批种子总数固定，按日期输入已发芽的累计数量。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
