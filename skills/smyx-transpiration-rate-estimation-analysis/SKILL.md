---
name: smyx-transpiration-rate-estimation-analysis
version: 1.0.25
license: MIT-0
displayName: Control-Adjusted Plant Water-Loss Rate | 植物对照校正失水速率
description: Calculate water-loss rate from timed weighings and a measured control. | 按称量时点并扣除空白对照失水，计算植物系统失水速率。
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Control-Adjusted Plant Water-Loss Rate | 植物对照校正失水速率

Calculate water-loss rate from timed weighings and a measured control. 按称量时点并扣除空白对照失水，计算植物系统失水速率。

Use Python 3.11 or newer and one of the supported formats, UTF-8 CSV. Obtain explicit approval to read the selected files. Run the command from the installed skill directory.

使用 Python 3.11 或更高版本，支持 UTF-8 CSV。 读取所选素材前先取得本次明确同意，从技能安装目录运行。

```sh
python -m pip install -r requirements.txt
python -m scripts.smyx_transpiration_rate_estimation_analysis --input ./weighings.csv --consent
```

CSV columns in order are `elapsed_hours,plant_system_g,control_system_g`. Record both weights at each time. CSV 表头依次为 `elapsed_hours,plant_system_g,control_system_g`。每个时点记录植株系统和同期空白对照的重量。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
