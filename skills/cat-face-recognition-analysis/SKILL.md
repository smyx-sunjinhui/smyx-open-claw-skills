---
name: "cat-face-recognition-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Cat appearance and nose marking comparison | 猫咪外观与鼻部标记比对"
description: "Compare head-image similarity and nose-to-fur contrast in two selected cat photographs for manual review. | 比较两张猫咪照片的头部外观及鼻部相对浅色被毛的明暗，提供人工复核线索。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Cat appearance and nose marking comparison | 猫咪外观与鼻部标记比对

Compare head-image similarity and nose-to-fur contrast in two selected cat photographs for manual review.

比较两张猫咪照片的头部外观及鼻部相对浅色被毛的明暗，提供人工复核线索。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected JPG file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 JPG 文件。

```sh
python3 -m scripts.cat_face_recognition_analysis --input ./record.jpg --consent --reference ./reference.jpg --model ./mobilenet_v3_small.tflite --region 25,34,44,63 --nose 38,54,40,56 --fur 35,53,37,56 --reference-region 20,16,70,54 --reference-nose 47,45,52,47 --reference-fur 41,41,45,44
```

Choose a single JPEG or PNG.

Install requirements.txt. Supply the [official MobileNet V3 Small Image Embedder](https://storage.googleapis.com/mediapipe-models/image_embedder/mobilenet_v3_small/float32/1/mobilenet_v3_small.tflite) as a local file. Obtain approval for both photos. For each image, mark the head, its nose, and nearby light fur, in integer percentages. Use clearly visible areas and view the output as appearance evidence for manual comparison. 安装依赖并选定两张照片、各自的猫头区域、鼻部区域及附近浅色被毛。结果用于外观复核。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
