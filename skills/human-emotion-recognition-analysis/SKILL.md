---
name: "human-emotion-recognition-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Visible bilateral mouth-corner movement review | 照片双侧嘴角上扬复核"
description: "Review whether both corners of the mouth appear raised in a selected and explicitly authorized adult portrait | 复核本人或明确授权的成人照片中双侧嘴角是否可见上扬"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Visible bilateral mouth-corner movement review | 照片双侧嘴角上扬复核

Review whether both corners of the mouth appear raised in a selected and explicitly authorized adult portrait

复核本人或明确授权的成人照片中双侧嘴角是否可见上扬

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected JPG file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 JPG 文件。

```sh
python3 -m scripts.human_emotion_recognition_analysis --input ./record.jpg --consent --model ./face_landmarker.task --region 0,0,100,100
```

Choose a single JPEG or PNG.

Choose a front or slightly turned view of one adult with the lower face unobstructed. Select the visible face in left, top, right, bottom image percentages. Results describe facial geometry and model confidence for visual review. Install `python3 -m pip install -r requirements.txt` and prepare the local [Face Landmarker task](https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task), SHA-256 `64184e229b263107bc2b804c6625db1341ff2bb731874b0bcc2fe6544e0bc9ff`.

使用单名成人正面或轻微侧转、下半脸无遮挡的照片。按左、上、右、下百分比选择面部。输出仅描述双侧嘴角的可见几何动作和模型系数，供人工回看。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
