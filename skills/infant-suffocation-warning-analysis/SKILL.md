---
name: "infant-suffocation-warning-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Care recording visibility log | 照护录像可见性记录"
description: "Summarize guardian-approved manual marks of clear, blocked and out-of-frame intervals in a care recording | 汇总经监护人同意的清楚、遮挡和离开取景标注区间"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Care recording visibility log | 照护录像可见性记录

Run with Python 3.11 or later from the installation directory after obtaining explicit approval to read the selected files.

从安装目录使用 Python 3.11 或更高版本运行。读取所选文件前，取得用户本次明确同意。

```sh
python3 -m scripts.infant_suffocation_warning_analysis --input ./visibility.csv --clip-seconds 20 --consent
```

Use a CSV with columns `start_s,end_s,state`. After looking at the selected view, mark ordered intervals as `clear`, `blocked`, or `out_of_frame`. Give the total duration in seconds. Mark unreadable images as `blocked` when the selected view cannot be seen. Leave unreviewed time blank, including before the first and after the last mark.

CSV 表头为 `start_s,end_s,state`。填写片段总秒数，将已回看区间按顺序标记为清楚、被遮挡或离开取景。画面模糊导致所选区域无法看清时，可以标记为被遮挡。未回看的区间留空，包括首尾。

The output shows duration by state, time gaps and the longest continuous blocked interval. It is intended for reviewing recording coverage.

结果包含各类时长、未复核时间和最长连续遮挡时长，供回看录像取景覆盖情况。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
