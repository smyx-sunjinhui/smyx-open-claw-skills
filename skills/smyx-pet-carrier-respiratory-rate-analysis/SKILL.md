---
name: "smyx-pet-carrier-respiratory-rate-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Carrier Breathing Count Review | 宠物航空箱呼吸标注复核"
description: "Keep documented breathing counts while the carrier is stationary and moving separate. | 分别汇总航空箱静止和移动期间已标注的呼吸计数。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Carrier Breathing Count Review | 宠物航空箱呼吸标注复核

Keep documented breathing counts while the carrier is stationary and moving separate.

分别汇总航空箱静止和移动期间已标注的呼吸计数。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_pet_carrier_respiratory_rate_analysis --input ./record.csv --consent
```

Input uses the CSV columns `start_s,end_s,breathing_cycles,carrier_state` in this order.

CSV 表头按顺序填写 `start_s,end_s,breathing_cycles,carrier_state`。

状态为 stationary 或 moving。只标注能看清动作的区间，遮挡窗留空档。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
