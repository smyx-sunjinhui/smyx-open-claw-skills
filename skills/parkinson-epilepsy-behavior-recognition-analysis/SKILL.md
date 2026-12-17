---
name: parkinson-epilepsy-behavior-recognition-analysis
version: 1.2.1
license: MIT-0
displayName: Visible movement interval comparison | 可见动作时段对比
description: Compare manually marked movement events between two selected observation windows | 比较两个选定时段中用户手工标注的可见动作事件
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
# Visible movement interval comparison | 可见动作时段对比

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected file.

从安装目录使用 Python 3.11 或更高版本运行。读取所选文件前取得用户本次明确同意。

```sh
python3 -m scripts.parkinson_epilepsy_behavior_recognition_analysis --input ./events.csv --consent --reference-s 12 --comparison-s 12 --confirm-paid-cloud
```

Use a CSV with columns `window,start_s,end_s`, where `window` is `reference` or `comparison`. Give both reviewed clip lengths in seconds. Enter ordered non-overlapping events inside each window, with timestamps relative to its start. Review both full windows even if one contains no events.

CSV 表头为 `window,start_s,end_s`，时段取 `reference` 或 `comparison`。填入两个已全段复核的片段总秒数。事件时间相对于该段开头，各段内按顺序填写不重叠的事件。无事件的片段也应完整复核。

Compare event counts, total marked time, proportion of each window, and the longest event. Output describes only the supplied observations.

结果对比事件次数、标注总时长、占片段比例和最长事件时长。结果仅描述输入标注，不作健康判断。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
