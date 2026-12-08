---
name: "smyx-elderly-drinking-frequency-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Logged Cup Lifts and Drinking Sessions | 饮水杯拿起和饮水时段复核"
description: "Count logged cup lifts and group nearby verified drinking events. | 统计已核实的拿杯动作，并按所设时间间隔合并饮水时段。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Logged Cup Lifts and Drinking Sessions | 饮水杯拿起和饮水时段复核

Count logged cup lifts and group nearby verified drinking events.

统计已核实的拿杯动作，并按所设时间间隔合并饮水时段。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_elderly_drinking_frequency_analysis --input ./record.csv --consent --session-gap-s 25
```

Input uses the CSV columns `elapsed_s` in this order.

CSV 表头按顺序填写 `elapsed_s`。

按秒列出已核实的事件。连续间隔大于 session-gap-s 时起一个新时段。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
