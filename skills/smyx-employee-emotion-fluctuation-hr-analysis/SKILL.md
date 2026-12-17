---
name: smyx-employee-emotion-fluctuation-hr-analysis
version: 1.2.1
license: MIT-0
displayName: Anonymous paired team self-report summary | 团队自愿匿名自评汇总
description: Summarize the median change in paired voluntary comfort ratings for a single team | 汇总同一团队自愿提交的前后舒适度自评中位变化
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
# Anonymous paired team self-report summary | 团队自愿匿名自评汇总

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Summarize the median change in paired voluntary comfort ratings for a single team

汇总同一团队自愿提交的前后舒适度自评中位变化

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_employee_emotion_fluctuation_hr_analysis --input ./record.csv --consent --confirm-paid-cloud
```

Input uses the CSV columns `response_code,before,after` in this order.

CSV 表头按顺序填写 `response_code,before,after`。

Use a new random response code per participant for this collection and one pair of 1–5 ratings per code. Leave an unavailable rating blank. Run once on the complete group. At least eight complete pairs are needed before the report shows the team median change. The input should contain only response codes and selected ratings.

使用本次收集专用的随机编号，每人只提交一条自愿记录，前后评级均采用同一 1–5 量表。缺项留空。汇总同一整组，至少八对有效记录才输出团队中位变化。输入只填本次编号和自评。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
