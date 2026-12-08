---
name: "smyx-reptile-feeding-refusal-vomiting-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Reviewed Reptile Feeding Outcomes | 爬宠投食与未采食记录复核"
description: "Summarize a keeper's documented feeding outcomes and dates for review. | 汇总养护者已核对的爬宠投喂结果和未采食日期。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Reviewed Reptile Feeding Outcomes | 爬宠投食与未采食记录复核

Summarize a keeper's documented feeding outcomes and dates for review.

汇总养护者已核对的爬宠投喂结果和未采食日期。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_reptile_feeding_refusal_vomiting_analysis --input ./record.csv --consent
```

Input uses the CSV columns `date,outcome` in this order.

CSV 表头按顺序填写 `date,outcome`。

结果为 ate、refused、unobserved 或 regurgitation_reported。比例按已确认是否采食的记录计算。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
