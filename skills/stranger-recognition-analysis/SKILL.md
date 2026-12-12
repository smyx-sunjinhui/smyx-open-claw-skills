---
name: "stranger-recognition-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Unmatched portrait review | 照片未匹配复核"
description: "Review whether one approved adult portrait matches any explicitly selected local reference. Use the result to review the selected set. | 复核一张已授权的成人照片是否匹配本次选定的本机参考照片，结果限于所选参考集。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Unmatched portrait review | 照片未匹配复核

Use Python 3.11 or later in the installation directory. Install the bundled requirements. Obtain approval for this comparison from each adult shown in the probe and reference photos. Choose clear, single-adult JPEG, PNG or WebP portraits with a frontal or moderately angled view.

在安装目录使用 Python 3.11 或更高版本，安装包内依赖。请在运行前取得待比较照片和参考照片中每位成人对本次比对的明确同意。选用单人、清晰、正面或小幅侧转的 JPEG、PNG 或 WebP。

Download the official [YuNet detector](https://huggingface.co/opencv/face_detection_yunet/resolve/main/face_detection_yunet_2023mar.onnx) and [SFace INT8 recognizer](https://huggingface.co/opencv/face_recognition_sface/resolve/main/face_recognition_sface_2021dec_int8.onnx) once. Supply their local paths on each run. The command verifies the exact model files.

从上述来源下载模型，在命令中指定本机文件路径，运行前会校验模型文件。

```sh
python3 -m scripts.stranger_recognition_analysis --input ./approved.jpg \
  --reference reference-a ./reference-a.jpg --reference reference-b ./reference-b.jpg \
  --detector ./face_detection_yunet_2023mar.onnx \
  --recognizer ./face_recognition_sface_2021dec_int8.onnx --consent
```

Select up to eight reference labels and up to three reference photos per label. Use short non-identifying labels. Repeat a label to supply another approved photo of the same adult. The result is a match, no match within the supplied set, or uncertain when views or comparisons are inadequate. Use it for review of the selected photos.

最多选择 8 个参考代号，每个代号最多 3 张照片。用简短代号，同一成人有多张照片时重复同一个代号。结果包括匹配、在所选参考集中未匹配、或因画面和比对证据不足而无法确认。适用范围是本次所选的照片。

The output gives reference-set status without printing any reference label. 结果只含参考集匹配状态。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
