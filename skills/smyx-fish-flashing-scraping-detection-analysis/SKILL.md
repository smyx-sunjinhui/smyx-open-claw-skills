---
name: "smyx-fish-flashing-scraping-detection-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Aquarium Boundary Contact Log | 水族缸壁接触记录复核"
description: "Distinguish and summarize observed mouth and body contact periods from the annotated tank footage timeline. | 根据人工已核对的水族片段时段，区分并汇总口部和体侧与缸壁接触。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Aquarium Boundary Contact Log | 水族缸壁接触记录复核

Distinguish and summarize observed mouth and body contact periods from the annotated tank footage timeline.

根据人工已核对的水族片段时段，区分并汇总口部和体侧与缸壁接触。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_fish_flashing_scraping_detection_analysis --input ./record.csv --consent
```

Input uses the CSV columns `start_s,end_s,state` in this order.

CSV 表头按顺序填写 `start_s,end_s,state`。

Use mouth_contact, flank_contact, clear_separation or unclear. Mark only visible intervals. Unchecked gaps are reported separately.

按素材填已能看清的接触位置和时段，不能判定的标记 unclear。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
