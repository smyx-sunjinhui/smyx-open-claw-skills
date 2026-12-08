---
name: "smyx-child-bedtime-soothing-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Bedtime routine review | 睡前流程记录复核"
description: "Summarize annotated reading, quiet activity and settling intervals and show how long the observed routine took. | 按标注汇总阅读、安静活动和安顿时长，并给出睡前流程跨度。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Bedtime routine review | 睡前流程记录复核

Summarize annotated reading, quiet activity and settling intervals and show how long the observed routine took.

按标注汇总阅读、安静活动和安顿时长，并给出睡前流程跨度。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_child_bedtime_soothing_analysis --input ./record.csv --consent
```

Input uses the CSV columns `start_s,end_s,state` in this order.

CSV 表头按顺序填写 `start_s,end_s,state`。

Use reading, quiet_activity and settling. settling marks the start of the observed wind-down step.

输入家庭自行标注的流程。优先使用去标识记录。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
