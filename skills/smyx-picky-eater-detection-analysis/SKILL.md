---
name: "smyx-picky-eater-detection-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Weighed Pet Food Comparison | 宠物分餐称量对比"
description: "Compare measured consumption across repeatedly offered foods. | 按食物分组对比多次实际称量的摄入量和比例。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Weighed Pet Food Comparison | 宠物分餐称量对比

Compare measured consumption across repeatedly offered foods.

按食物分组对比多次实际称量的摄入量和比例。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_picky_eater_detection_analysis --input ./record.csv --consent
```

Input uses the CSV columns `food,offered_g,leftover_g,spilled_g` in this order.

CSV 表头按顺序填写 `food,offered_g,leftover_g,spilled_g`。

两种以上食物使用不同短标签。投喂、剩余和洒落全部按克记录，比例按总投喂重量加权。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
