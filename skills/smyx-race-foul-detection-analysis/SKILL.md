---
name: "smyx-race-foul-detection-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Race Start Timestamp Review | 宠物竞赛起跑时间点复核"
description: "Compare reviewer-marked lane crossings with a supplied start time and tolerance. | 按已核对的时间点比较各赛道首次越线和正式起跑时刻。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Race Start Timestamp Review | 宠物竞赛起跑时间点复核

Compare reviewer-marked lane crossings with a supplied start time and tolerance.

按已核对的时间点比较各赛道首次越线和正式起跑时刻。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_race_foul_detection_analysis --input ./record.csv --consent --official-start-s 10 --tolerance-s 0.05
```

Input uses the CSV columns `lane,first_crossing_s` in this order.

CSV 表头按顺序填写 `lane,first_crossing_s`。

使用同一视频或计时基准，赛道编号唯一。超出所给时间容差的提前记录供裁判复核。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
