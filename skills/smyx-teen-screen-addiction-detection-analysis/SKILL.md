---
name: "smyx-teen-screen-addiction-detection-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Screen-use Session Summary | 屏幕使用记录分组汇总"
description: "Summarize reviewed device-use periods by supplied app category. | 按导出或手工核对的类别汇总屏幕使用时段。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Screen-use Session Summary | 屏幕使用记录分组汇总

Summarize reviewed device-use periods by supplied app category.

按导出或手工核对的类别汇总屏幕使用时段。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_teen_screen_addiction_detection_analysis --input ./record.csv --consent
```

Input uses the CSV columns `start_s,end_s,category` in this order.

CSV 表头按顺序填写 `start_s,end_s,category`。

同一视图中的会话不能重叠。分类及起止时间来自已核对的记录，不需要账号或设备标识。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
