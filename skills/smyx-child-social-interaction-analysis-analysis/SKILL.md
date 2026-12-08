---
name: "smyx-child-social-interaction-analysis-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Anonymous Dialogue Overlap Review | 匿名双人对话时段复核"
description: "Summarize speaking intervals and overlapping time between two anonymous, manually marked speaker tracks. | 汇总两路匿名人工对话标注的时长、段数及重叠时段。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Anonymous Dialogue Overlap Review | 匿名双人对话时段复核

Summarize speaking intervals and overlapping time between two anonymous, manually marked speaker tracks.

汇总两路匿名人工对话标注的时长、段数及重叠时段。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_child_social_interaction_analysis_analysis --input ./record.csv --consent
```

Input uses the CSV columns `start_s,end_s,speaker` in this order.

CSV 表头按顺序填写 `start_s,end_s,speaker`。

Mark participants A and B without including names or dialogue text. Intervals must have positive duration and follow time order within each track.

使用 A 和 B 标注观察到的说话起止，输入表无需姓名、录音或话语内容。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
