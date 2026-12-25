---
name: smyx-pregnancy-emotion-soothing-analysis
version: "1.2.2"
license: MIT-0
displayName: Personal comfort activity ratings review | 本人舒缓活动前后自评复盘
description: Summarize voluntary before-and-after comfort ratings for self-selected rest or companionship activities
  | 汇总本人自选休息或陪伴活动前后的自愿舒适度评分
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
# Personal comfort activity ratings review | 本人舒缓活动前后自评复盘

## 首次试用 | First run

在解压目录使用 Python 3.11+，运行 python3 -IB start.py --lang zh。Windows 可用 Start.cmd，macOS 可用 Start.command，Linux 可用 sh start.sh。随包样例的本机计算结果。样例不需要账号，不占额度。每位用户有 10 次免费额度。用前请核对 OpenAPI 账号余额和数据范围，超出免费额度按账号规则计费。

Run python3 -IB start.py --lang en from the extracted folder with Python 3.11+. On Windows use Start.cmd, on macOS Start.command and on Linux sh start.sh. Local calculation on the included fixture. The included example needs no account and uses no credits. Each user gets 10 free uses. Check your OpenAPI balance and the data to be sent before each run. Account rates apply after the free allowance.

试用指令示例 · 帮我试用「本人舒缓活动前后自评复盘」。只运行随包样例并用中文解释结果和限制。需要我的文件、安装依赖或使用云额度前，逐项征得我的同意。

Example request · Try Personal comfort activity ratings review using only its bundled example. Explain the result and its limits in English. Ask me first before opening my files, installing anything or using cloud credits.

正式使用前运行 python3 start.py --check。需要安装依赖时，经同意后运行 python3 start.py --setup。仅在本次明确授权后使用 python3 start.py --run，逐项核对参数、文件及云端用量。请勿在聊天中提供密钥。

Before live use, check dependencies with python3 start.py --check. Install them only with permission via python3 start.py --setup. Use python3 start.py --run interactively and confirm parameters, file access and cloud use each time. Keep secrets out of chat.


## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Summarize voluntary before-and-after comfort ratings for self-selected rest or companionship activities

汇总本人自选休息或陪伴活动前后的自愿舒适度评分

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_pregnancy_emotion_soothing_analysis --input ./record.csv --consent --confirm-paid-cloud
```

Input uses the CSV columns `activity_code,duration_min,before,after` in this order.

CSV 表头按顺序填写 `activity_code,duration_min,before,after`。

Use one person’s own 0–10 comfort scale. Enter a duration in minutes and one activity code from `quiet_rest`, `music`, `conversation`, `reading` and `other`. Leave any missing rating blank. A single completed session contributes its direction only. Two or more completed sessions for the same activity also produce the median change. Review the paired ratings as a personal record.

使用本人一贯采用的 0–10 舒适度量表。记录已自主选择的活动、实际分钟数和前后自评，缺项留空。单次记录仅计入变化方向，同类活动至少两次完成配对时才计算中位变化。输出用于本人回顾。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
