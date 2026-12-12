---
name: "smyx-vomiting-regurgitation-detection-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Pet mouth evidence log | 宠物口部可见线索记录"
description: "Summarize manually marked mouth movement, nearby material and visible outflow in an authorized pet recording | 汇总在授权宠物素材中人工标注的口部动作、附近物质与清楚可见的流出线索"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Pet mouth evidence log | 宠物口部可见线索记录

Run with Python 3.11 or later from the installation directory after obtaining explicit approval to read the selected files.

从安装目录使用 Python 3.11 或更高版本运行。读取所选文件前，取得用户本次明确同意。

```sh
python3 -m scripts.smyx_vomiting_regurgitation_detection_analysis --input ./observations.csv --consent
```

Use a CSV with columns `time_s,evidence`. Mark times in increasing order. For a photograph, use 0 as the timestamp. Assign one mark per timestamp.

CSV 表头为 `time_s,evidence`。按时间递增标注。照片可用 0 秒，单个时点只填一个标记。

- `outflow_visible` when material can clearly be seen leaving the mouth | 清楚看到有物质从口部流出。
- `mouth_only` when the mouth is visible and the frame gives no evidence of outflow | 口部可见，画面中未见流出线索。
- `material_nearby` when material is nearby but the frame does not establish its source | 附近可见物质，但画面无法确认来源。
- `unusable` when the view is inadequate | 画面无法复核。

The report counts each marked observation separately and includes the marked outflow times for review. Several marked times may show the same event. The report describes only the supplied evidence and does not infer its cause or make treatment decisions.

结果按标记分类计数，并保留流出线索的时点便于回看。多个时点可能属于同一事件。结果仅描述标注线索，不推断原因或给出治疗判断。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
