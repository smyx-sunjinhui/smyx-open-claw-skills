---
name: smyx-reptile-circadian-activity-analysis
version: 1.0.25
license: MIT-0
displayName: Reptile Enclosure Light-Cycle Clip Comparison | 爬宠箱照明时段片段对比
description: Compare image changes between two authorized clips labeled as lights on and lights off. | 对比用户标为开灯与关灯的两份爬宠箱录像中的抽样画面变化。
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Reptile Enclosure Light-Cycle Clip Comparison | 爬宠箱照明时段片段对比

Compare image changes between two authorized clips labeled as lights on and lights off. 对比用户标为开灯与关灯的两份爬宠箱录像中的抽样画面变化。

Use Python 3.11 or newer. Supported formats are MP4, MOV, or AVI. Ask for explicit approval to process the selected local file or files before running. Run from the installed skill directory.

使用 Python 3.11 或更高版本。支持 MP4, MOV, or AVI。 在运行前取得用户对本次所选本机素材的明确同意，从技能安装目录执行。

```sh
python -m pip install -r requirements.txt
python -m scripts.smyx_reptile_circadian_activity_analysis --lights-on ./day.mp4 --lights-off ./night.mp4 --region 10 20 90 90 --consent
```

Use a fixed camera with the same framing. The output gives measurable image differences for each clip. Review lighting and camera movement before interpreting long-term activity. 用同一固定机位录制，并截取开灯和关灯时段各一段足够长的录像。报告各时段的画面变化指标。结合多天连续记录复核活动节律。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
