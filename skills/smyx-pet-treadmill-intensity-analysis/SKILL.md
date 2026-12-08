---
name: "smyx-pet-treadmill-intensity-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Measured Pet Treadmill Log | 宠物跑步机速度与实测脉搏复核"
description: "Use measured belt speeds to estimate distance and summarize any supplied pulse readings. | 用实测带速计算已覆盖时段的参考距离，并汇总提供的脉搏读数。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Measured Pet Treadmill Log | 宠物跑步机速度与实测脉搏复核

Use measured belt speeds to estimate distance and summarize any supplied pulse readings.

用实测带速计算已覆盖时段的参考距离，并汇总提供的脉搏读数。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_pet_treadmill_intensity_analysis --input ./record.csv --consent --max-gap-s 15
```

Input uses the CSV columns `elapsed_s,speed_m_s,heart_bpm` in this order.

CSV 表头按顺序填写 `elapsed_s,speed_m_s,heart_bpm`。

速度用米每秒，未直接测量脉搏时该列留空。最大采样间隔外的时间计为缺口。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
