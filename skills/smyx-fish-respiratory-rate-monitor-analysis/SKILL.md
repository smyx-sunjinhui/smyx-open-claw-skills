---
name: "smyx-fish-respiratory-rate-monitor-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Recorded Fish Gill Cover Cadence | 鱼鳃开合标注频率复核"
description: "Compute gill-cover cadence from video windows with a time base and recorded counts. | 按有时间基准的观察窗和已记录的鳃盖开合计数计算频次。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Recorded Fish Gill Cover Cadence | 鱼鳃开合标注频率复核

Compute gill-cover cadence from video windows with a time base and recorded counts.

按有时间基准的观察窗和已记录的鳃盖开合计数计算频次。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_fish_respiratory_rate_monitor_analysis --input ./record.csv --consent
```

Input uses the CSV columns `start_s,end_s,gill_cycles` in this order.

CSV 表头按顺序填写 `start_s,end_s,gill_cycles`。

每个窗口互不重叠，使用实际持续秒数和完整开合次数。输出按有效时长加权。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
