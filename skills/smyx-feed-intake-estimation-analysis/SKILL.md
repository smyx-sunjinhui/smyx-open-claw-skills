---
name: smyx-feed-intake-estimation-analysis
version: 1.0.24
license: MIT-0
displayName: Measured Feed Intake Estimate | 畜禽称量采食量估算
description: Estimate feed consumption from offered, remaining and spilled feed weights. | 根据投喂、剩余和洒落的实际称量值估算采食量。
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Measured Feed Intake Estimate | 畜禽称量采食量估算

Estimate feed consumption from offered, remaining and spilled feed weights. 根据投喂、剩余和洒落的实际称量值估算采食量。

Use Python 3.11 or newer and one of the supported formats, UTF-8 CSV. Obtain explicit approval to read the selected files. Run the command from the installed skill directory.

使用 Python 3.11 或更高版本，支持 UTF-8 CSV。 读取所选素材前先取得本次明确同意，从技能安装目录运行。

```sh
python -m pip install -r requirements.txt
python -m scripts.smyx_feed_intake_estimation_analysis --input ./feed.csv --consent
```

CSV columns in order are `offered_g,remaining_g,spilled_g`. Enter grams for each observation. CSV 表头依次为 `offered_g,remaining_g,spilled_g`。每一条记录按克填入三次称量值。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
