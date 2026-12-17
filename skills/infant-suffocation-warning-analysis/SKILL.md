---
name: infant-suffocation-warning-analysis
version: 1.2.1
license: MIT-0
displayName: Care recording visibility log | 照护录像可见性记录
description: Summarize guardian-approved manual marks of clear, blocked and out-of-frame intervals in a care recording
  | 汇总经监护人同意的清楚、遮挡和离开取景标注区间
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
# Care recording visibility log | 照护录像可见性记录

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Run with Python 3.11 or later from the installation directory after obtaining explicit approval to read the selected files.

从安装目录使用 Python 3.11 或更高版本运行。读取所选文件前，取得用户本次明确同意。

```sh
python3 -m scripts.infant_suffocation_warning_analysis --input ./visibility.csv --clip-seconds 20 --consent --confirm-paid-cloud
```

Use a CSV with columns `start_s,end_s,state`. After looking at the selected view, mark ordered intervals as `clear`, `blocked`, or `out_of_frame`. Give the total duration in seconds. Mark unreadable images as `blocked` when the selected view cannot be seen. Leave unreviewed time blank, including before the first and after the last mark.

CSV 表头为 `start_s,end_s,state`。填写片段总秒数，将已回看区间按顺序标记为清楚、被遮挡或离开取景。画面模糊导致所选区域无法看清时，可以标记为被遮挡。未回看的区间留空，包括首尾。

The output shows duration by state, time gaps and the longest continuous blocked interval. It is intended for reviewing recording coverage.

结果包含各类时长、未复核时间和最长连续遮挡时长，供回看录像取景覆盖情况。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
