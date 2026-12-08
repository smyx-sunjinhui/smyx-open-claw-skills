---
name: "smyx-living-alone-rhythm-anomaly-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Daily Activity Time Comparison | 居家活动记录与参考时间对比"
description: "Compare user-logged event times with their supplied reference times. | 对比用户登记的活动时间与本人的参考时间。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Daily Activity Time Comparison | 居家活动记录与参考时间对比

Compare user-logged event times with their supplied reference times.

对比用户登记的活动时间与本人的参考时间。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_living_alone_rhythm_anomaly_analysis --input ./record.csv --consent --review-deviation-min 30
```

Input uses the CSV columns `date,event,observed,reference` in this order.

CSV 表头按顺序填写 `date,event,observed,reference`。

使用同一当地时区，observed 和 reference 为 HH:MM。按最短钟面差比较跨午夜记录。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
