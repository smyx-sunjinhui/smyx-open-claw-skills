---
name: "unaccompanied-monitoring-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Companion Presence Interval Review | 陪伴与独处状态记录"
description: "Review explicitly annotated alone, accompanied, out-of-view and unavailable intervals. | 复核已标注的独处、陪伴、画面外和未观察区间。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Companion Presence Interval Review | 陪伴与独处状态记录

Review explicitly annotated alone, accompanied, out-of-view and unavailable intervals.

复核已标注的独处、陪伴、画面外和未观察区间。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.unaccompanied_monitoring_analysis --input ./record.csv --consent
```

Input uses the CSV columns `start_s,end_s,state` in this order.

CSV 表头按顺序填写 `start_s,end_s,state`。

状态填 alone、with_companion、outside_view 或 unobserved。画面外的时段独立计入。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
