---
name: smyx-pet-climbing-frame-heatmap-analysis
version: 1.0.25
license: MIT-0
displayName: Climbing Frame Activity Heatmap | 宠物爬架画面活动热图
description: Map where the visible scene changes within a fixed-camera view of a climbing frame. | 对固定机位、用户框选的爬架画面生成变化热图。
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Climbing Frame Activity Heatmap | 宠物爬架画面活动热图

Map where the visible scene changes within a fixed-camera view of a climbing frame. 对固定机位、用户框选的爬架画面生成变化热图。

Use Python 3.11 or newer and one of the supported formats, MP4, MOV, AVI. Obtain explicit approval to read the selected files. Run the command from the installed skill directory.

使用 Python 3.11 或更高版本，支持 MP4, MOV, AVI。 读取所选素材前先取得本次明确同意，从技能安装目录运行。

```sh
python -m pip install -r requirements.txt
python -m scripts.smyx_pet_climbing_frame_heatmap_analysis --input ./rack.mp4 --region 10 10 90 90 --consent
```

Rows run top to bottom and columns left to right. A larger value means a greater proportion of changed pixels in that cell. Use the original video to attribute the change. 四行四列按从上到下、从左到右排列。数值越大表示格内变化像素占比越高，请回看原片确认变化来源。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
