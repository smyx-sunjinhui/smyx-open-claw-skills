---
name: "smyx-flowering-date-prediction-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Historical Flowering Date Baseline | 开花日期历史基线"
description: "Estimate a seasonal flowering date from comparable historical records and show the observed range. | 从可比历史观测推算花期基线，并给出实测日期范围。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Historical Flowering Date Baseline | 开花日期历史基线

Estimate a seasonal flowering date from comparable historical records and show the observed range.

从可比历史观测推算花期基线，并给出实测日期范围。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_flowering_date_prediction_analysis --input ./record.csv --consent --target-year 2025 --lookback-years 15
```

Input uses the CSV columns `date` in this order.

CSV 表头按顺序填写 `date`。

每行填写同地点、同品种和同一开花阶段的 YYYY-MM-DD，每年一条。日期范围反映历史记录。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
