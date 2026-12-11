---
name: "parkinson-epilepsy-behavior-recognition-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Visible movement interval comparison | 可见动作时段对比"
description: "Compare manually marked movement events between two selected observation windows | 比较两个选定时段中用户手工标注的可见动作事件"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Visible movement interval comparison | 可见动作时段对比

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected file.

从安装目录使用 Python 3.11 或更高版本运行。读取所选文件前取得用户本次明确同意。

```sh
python3 -m scripts.parkinson_epilepsy_behavior_recognition_analysis --input ./events.csv --consent --reference-s 12 --comparison-s 12
```

Use a CSV with columns `window,start_s,end_s`, where `window` is `reference` or `comparison`. Give both reviewed clip lengths in seconds. Enter ordered non-overlapping events inside each window, with timestamps relative to its start. Review both full windows even if one contains no events.

CSV 表头为 `window,start_s,end_s`，时段取 `reference` 或 `comparison`。填入两个已全段复核的片段总秒数。事件时间相对于该段开头，各段内按顺序填写不重叠的事件。无事件的片段也应完整复核。

Compare event counts, total marked time, proportion of each window, and the longest event. Output describes only the supplied observations.

结果对比事件次数、标注总时长、占片段比例和最长事件时长。结果仅描述输入标注，不作健康判断。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
