---
name: "smyx-employee-emotion-fluctuation-hr-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Anonymous paired team self-report summary | 团队自愿匿名自评汇总"
description: "Summarize the median change in paired voluntary comfort ratings for a single team | 汇总同一团队自愿提交的前后舒适度自评中位变化"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Anonymous paired team self-report summary | 团队自愿匿名自评汇总

Summarize the median change in paired voluntary comfort ratings for a single team

汇总同一团队自愿提交的前后舒适度自评中位变化

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_employee_emotion_fluctuation_hr_analysis --input ./record.csv --consent
```

Input uses the CSV columns `response_code,before,after` in this order.

CSV 表头按顺序填写 `response_code,before,after`。

Use a new random response code per participant for this collection and one pair of 1–5 ratings per code. Leave an unavailable rating blank. Run once on the complete group. At least eight complete pairs are needed before the report shows the team median change. The input should contain only response codes and selected ratings.

使用本次收集专用的随机编号，每人只提交一条自愿记录，前后评级均采用同一 1–5 量表。缺项留空。汇总同一整组，至少八对有效记录才输出团队中位变化。输入只填本次编号和自评。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
