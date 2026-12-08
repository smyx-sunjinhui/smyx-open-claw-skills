---
name: "smyx-adaptive-pet-drying-temperature-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Drying Cycle Temperature Profile | 宠物烘干实测温度曲线对比"
description: "Compare two measured drying cycles by peak temperature and average rate of change. | 比较两次实测烘干记录的峰值和平均温度变化，供设备记录复核。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Drying Cycle Temperature Profile | 宠物烘干实测温度曲线对比

Compare two measured drying cycles by peak temperature and average rate of change.

比较两次实测烘干记录的峰值和平均温度变化，供设备记录复核。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_adaptive_pet_drying_temperature_analysis --input ./record.csv --consent
```

Input uses the CSV columns `run,elapsed_s,chamber_temp_c` in this order.

CSV 表头按顺序填写 `run,elapsed_s,chamber_temp_c`。

run 填 baseline 或 comparison。两组各自按仪表计时排列，分开计算升降温变化。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
