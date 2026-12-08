---
name: "smyx-excitement-calming-guide-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Activity settling interval review | 活动转安静时间复核"
description: "Summarize elapsed time from each marked active start to the next marked calm start. | 统计标注为活跃的起点到下一次安静起点的时长。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Activity settling interval review | 活动转安静时间复核

Summarize elapsed time from each marked active start to the next marked calm start.

统计标注为活跃的起点到下一次安静起点的时长。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_excitement_calming_guide_analysis --input ./record.csv --consent
```

Input uses the CSV columns `time_s,state` in this order.

CSV 表头按顺序填写 `time_s,state`。

Use a state change log with active and calm markers. The oldest open active start remains in effect until a calm marker. The recorded ending may be incomplete.

填写状态变化记录。序列在活跃时结束会提示待观察。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
