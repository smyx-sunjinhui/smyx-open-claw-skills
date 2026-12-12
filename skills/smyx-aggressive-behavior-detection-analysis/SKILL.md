---
name: "smyx-aggressive-behavior-detection-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Goat head spacing in a photograph | 照片中山羊头部间距复核"
description: "Measure image-plane spacing between two visible goat heads in individually selected regions | 测量照片中两只山羊可见头部在画面上的相对间距"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Goat head spacing in a photograph | 照片中山羊头部间距复核

Run with Python 3.11 or later from the installation directory after obtaining explicit approval to read the selected files.

从安装目录使用 Python 3.11 或更高版本运行。读取所选文件前，取得用户本次明确同意。

```sh
python3 -m scripts.smyx_aggressive_behavior_detection_analysis --input ./herd.jpg --region 10,20,55,85 --second 50,15,90,90 --near-pct 15 --model ./end2end.onnx --consent
```

Install the bundled requirements. From the [official OpenMMLab RTMPose AP-10K archive](https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/onnx_sdk/rtmpose-m_simcc-ap10k_pt-aic-coco_210e-256x256-7a041aa1_20230206.zip), extract only `end2end.onnx`. The command verifies its checksum. Select one local photo with two clearly visible goats, using one rectangular region around each animal. Use integer coordinates from the displayed image in the order left,top,right,bottom.

安装包内依赖。从上述官方归档单独解压 `end2end.onnx`，命令会校验文件。选择一张能看清两只山羊的本机照片，分别框选两只动物。按显示方向填写左、上、右、下的整数百分比。

The result uses the midpoint between the two visible eyes on each animal. The distance and the threshold are percentages of the image width. When either head cannot be localized reliably, the result is unclear. A short image-plane distance can occur when animals are at different depths. Use the result to review the marked photograph.

分别取每只动物两只可见眼睛的中点，距离和阈值均按画面宽度的百分比计。任一头部定位不可靠时，结果标为不清楚。处在不同纵深的动物也可能在同一张照片中显得接近。请回看标注照片核实。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
