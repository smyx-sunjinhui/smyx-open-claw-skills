---
name: "smyx-pregnancy-emotion-soothing-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Personal comfort activity ratings review | 本人舒缓活动前后自评复盘"
description: "Summarize voluntary before-and-after comfort ratings for self-selected rest or companionship activities | 汇总本人自选休息或陪伴活动前后的自愿舒适度评分"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Personal comfort activity ratings review | 本人舒缓活动前后自评复盘

Summarize voluntary before-and-after comfort ratings for self-selected rest or companionship activities

汇总本人自选休息或陪伴活动前后的自愿舒适度评分

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_pregnancy_emotion_soothing_analysis --input ./record.csv --consent
```

Input uses the CSV columns `activity_code,duration_min,before,after` in this order.

CSV 表头按顺序填写 `activity_code,duration_min,before,after`。

Use one person’s own 0–10 comfort scale. Enter a duration in minutes and one activity code from `quiet_rest`, `music`, `conversation`, `reading` and `other`. Leave any missing rating blank. A single completed session contributes its direction only. Two or more completed sessions for the same activity also produce the median change. Review the paired ratings as a personal record.

使用本人一贯采用的 0–10 舒适度量表。记录已自主选择的活动、实际分钟数和前后自评，缺项留空。单次记录仅计入变化方向，同类活动至少两次完成配对时才计算中位变化。输出用于本人回顾。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
