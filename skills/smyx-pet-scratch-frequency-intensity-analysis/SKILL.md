---
name: "smyx-pet-scratch-frequency-intensity-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Reviewed Scratching Board Use | 猫抓板使用时段与划动次数复核"
description: "Count marked scratching sessions and recorded strokes from reviewed intervals. | 结合已核对的使用时段和划动次数，计算猫抓板的使用次数和活动期频次。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Reviewed Scratching Board Use | 猫抓板使用时段与划动次数复核

Count marked scratching sessions and recorded strokes from reviewed intervals.

结合已核对的使用时段和划动次数，计算猫抓板的使用次数和活动期频次。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_pet_scratch_frequency_intensity_analysis --input ./record.csv --consent --join-gap-s 2
```

Input uses the CSV columns `start_s,end_s,recorded_strokes` in this order.

CSV 表头按顺序填写 `start_s,end_s,recorded_strokes`。

相邻记录可按所设间隔归为一次。次数来自已核对的计数，采用实际有效秒数。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
