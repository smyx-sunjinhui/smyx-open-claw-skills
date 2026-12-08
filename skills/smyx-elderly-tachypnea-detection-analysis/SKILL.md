---
name: "smyx-elderly-tachypnea-detection-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Breathing Marks Agreement Review | 双人呼吸时点与测量复核"
description: "Calculate measured rates and agreement for paired, pre-reviewed breathing event marks over a known observation window. | 对照两组已配对的呼吸事件人工标注，核对已知观测窗内的计数、频率和一致性。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Breathing Marks Agreement Review | 双人呼吸时点与测量复核

Calculate measured rates and agreement for paired, pre-reviewed breathing event marks over a known observation window.

对照两组已配对的呼吸事件人工标注，核对已知观测窗内的计数、频率和一致性。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_elderly_tachypnea_detection_analysis --input ./record.csv --consent --start-s 0 --end-s 15 --tolerance-s 0.25
```

Input uses the CSV columns `annotation_a_s,annotation_b_s` in this order.

CSV 表头按顺序填写 `annotation_a_s,annotation_b_s`。

Enter paired independently marked timestamps in order. Use a known capture window and provide a comparison tolerance. Output records measurement agreement.

输入人工对齐的成对时间戳。观测窗包括起点、不包括终点。允差是两组标注时间之差的上限。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
