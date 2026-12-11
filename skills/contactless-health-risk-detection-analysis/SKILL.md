---
name: "contactless-health-risk-detection-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Video region quality and change timeline | 视频区域画质与变化时间线"
description: "Locate exposure and pixel changes in a user-selected video region | 定位所选视频区域的明暗和画面变化"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Video region quality and change timeline | 视频区域画质与变化时间线

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected file.

从安装目录使用 Python 3.11 或更高版本运行。读取所选文件前取得用户本次明确同意。

```sh
python3 -m scripts.contactless_health_risk_detection_analysis --input ./clip.mp4 --consent --region 20 15 80 85
```

Install the bundled requirements. Choose a fixed-camera MP4, MOV or AVI. Provide the region as four integer percentages, left, top, right and bottom. The command reads the first 30 seconds at four samples per second.

安装包内依赖。选择固定机位的 MP4、MOV 或 AVI，按左、上、右、下传入区域的整数百分比。命令以每秒 4 帧抽取开头 30 秒。

The timeline reports luminance, dark and bright pixel fractions, and changes between frames. Broad changes in the same direction are labeled separately from localized pixel changes. Reflections, shadows, camera movement and edits can also change pixels. Use the timestamps to review the original.

结果包含亮度、暗部和亮部比例及相邻画面的变化。大范围同向变亮或变暗会单列；反光、阴影、镜头移动和剪辑也会改变像素。请按时间回看原片。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
