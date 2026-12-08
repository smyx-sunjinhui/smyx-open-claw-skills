---
name: "pet-calming-trigger-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Pet trigger observation log | 宠物活动前序事件复核"
description: "Link observed vocal activity and settling events to preceding recorded environmental events within a 30-second window. | 将观察员标注的发声或安静时点与前 30 秒内最近的环境事件关联。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Pet trigger observation log | 宠物活动前序事件复核

Link observed vocal activity and settling events to preceding recorded environmental events within a 30-second window.

将观察员标注的发声或安静时点与前 30 秒内最近的环境事件关联。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.pet_calming_trigger_analysis --input ./record.csv --consent
```

Input uses the CSV columns `time_s,event` in this order.

CSV 表头按顺序填写 `time_s,event`。

Event values are door, visitor, noise, vocal_activity and settled. Report associations and elapsed seconds.

使用观察员标注。结果显示时序关联。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
