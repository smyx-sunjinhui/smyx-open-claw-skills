---
name: "smyx-elderly-toilet-time-abnormal-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Visit Duration Record Review | 私密空间出入时长记录复核"
description: "Review user-entered start and end timestamps and an optional review duration. | 根据用户填写的开始和结束时点汇总时长，也可标记超过自定复核时长的记录。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Visit Duration Record Review | 私密空间出入时长记录复核

Review user-entered start and end timestamps and an optional review duration.

根据用户填写的开始和结束时点汇总时长，也可标记超过自定复核时长的记录。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_elderly_toilet_time_abnormal_analysis --input ./record.csv --consent --review-duration-min 15
```

Input uses the CSV columns `start_s,end_s` in this order.

CSV 表头按顺序填写 `start_s,end_s`。

输入获授权的人工作答或已核对的出入时间，只使用时点数据。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
