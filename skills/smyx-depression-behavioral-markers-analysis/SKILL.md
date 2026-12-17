---
name: smyx-depression-behavioral-markers-analysis
version: 1.2.1
license: MIT-0
displayName: Daily activity record review | 日常活动时长记录复核
description: Compare voluntarily logged daily activity durations and distinguish missing days from recorded zero
  minutes | 汇总自愿记录的每日活动时长，并区分缺少记录和明确记录零分钟的日期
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
# Daily activity record review | 日常活动时长记录复核

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Compare voluntarily logged daily activity durations and distinguish missing days from recorded zero minutes

汇总自愿记录的每日活动时长，并区分缺少记录和明确记录零分钟的日期

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_depression_behavioral_markers_analysis --input ./record.csv --consent --from-date 2026-12-01 --to-date 2026-12-04 --confirm-paid-cloud
```

Input uses the CSV columns `date,activity,minutes` in this order.

CSV 表头按顺序填写 `date,activity,minutes`。

Enter one activity code from `movement`, `outside`, `social`, `routine`, `recreation` and `other`. Count each time block once and enter whole minutes. Choose up to 31 days. Records outside those dates are excluded. The report contains totals and explicitly missing dates.

每段活动填一个上列类别，用整数分钟记录。活动时段按主类别计一次。选择最多 31 天，输出期间内的活动时长、类别合计及缺少记录的日期。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
