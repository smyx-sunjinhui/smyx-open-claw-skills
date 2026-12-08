---
name: "elderly-bed-exit-wandering-monitoring-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Bed Exit and Room Passage Log | 离床与房门通行时序复核"
description: "Pair verified bed exits with the first recorded room exit during the same away period. | 把已核对的离床事件与同一离床时段内首次房门外出记录对应起来。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Bed Exit and Room Passage Log | 离床与房门通行时序复核

Pair verified bed exits with the first recorded room exit during the same away period.

把已核对的离床事件与同一离床时段内首次房门外出记录对应起来。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.elderly_bed_exit_wandering_monitoring_analysis --input ./record.csv --consent
```

Input uses the CSV columns `elapsed_s,event` in this order.

CSV 表头按顺序填写 `elapsed_s,event`。

使用同一计时基准，event 填 in_bed、bed_exit 或 room_exit。只汇总传感器或人工确认的事件。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
