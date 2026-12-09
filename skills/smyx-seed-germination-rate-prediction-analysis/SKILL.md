---
name: smyx-seed-germination-rate-prediction-analysis
version: 1.0.14
license: MIT-0
displayName: Observed Seed Germination | 种子发芽计数与观察比例
description: Calculate the observed germination percentage for a measured cohort. | 根据同一批种子的分日累计计数计算实测发芽比例。
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Observed Seed Germination | 种子发芽计数与观察比例

Calculate the observed germination percentage for a measured cohort. 根据同一批种子的分日累计计数计算实测发芽比例。

Use Python 3.11 or newer and one of the supported formats, UTF-8 CSV. Obtain explicit approval to read the selected files. Run the command from the installed skill directory.

使用 Python 3.11 或更高版本，支持 UTF-8 CSV。 读取所选素材前先取得本次明确同意，从技能安装目录运行。

```sh
python -m pip install -r requirements.txt
python -m scripts.smyx_seed_germination_rate_prediction_analysis --input ./germination.csv --consent
```

CSV columns in order are `day,total_seeds,germinated_count`. Use the same batch size throughout the series. CSV 表头依次为 `day,total_seeds,germinated_count`。同批种子总数固定，按日期输入已发芽的累计数量。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
