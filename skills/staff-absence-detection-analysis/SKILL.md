---
name: "staff-absence-detection-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Reviewed Duty Station Coverage | 岗位占用记录复核"
description: "Total reviewed duty station coverage and longest known uncovered interval. | 汇总岗位已核对的覆盖时长、最长已知空岗时段和未观察时段。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Reviewed Duty Station Coverage | 岗位占用记录复核

Total reviewed duty station coverage and longest known uncovered interval.

汇总岗位已核对的覆盖时长、最长已知空岗时段和未观察时段。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.staff_absence_detection_analysis --input ./record.csv --consent
```

Input uses the CSV columns `start_s,end_s,state` in this order.

CSV 表头按顺序填写 `start_s,end_s,state`。

只使用岗位状态 covered、uncovered 或 unobserved，不记录人员姓名或身份。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
