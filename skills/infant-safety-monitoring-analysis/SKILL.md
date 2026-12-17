---
name: infant-safety-monitoring-analysis
version: 1.2.1
license: MIT-0
displayName: Plush bear candidates inside a selected crib region | 婴儿床选区毛绒熊候选复核
description: Locate visible bear-shaped plush toy candidates in a manually chosen crib photo region | 在用户框选的婴儿床照片区域内定位可见的熊形毛绒玩具候选
metadata:
  processing-mode: signed-openapi-review
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins:
      - python3
      env:
      - SMYX_OPENAPI_ACCESS_KEY
      - SMYX_OPENAPI_SECRET_KEY
    primaryEnv: SMYX_OPENAPI_SECRET_KEY
---
# Plush bear candidates inside a selected crib region | 婴儿床选区毛绒熊候选复核

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Locate visible bear-shaped plush toy candidates in a manually chosen crib photo region

在用户框选的婴儿床照片区域内定位可见的熊形毛绒玩具候选

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected JPG file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 JPG 文件。

```sh
python3 -m scripts.infant_safety_monitoring_analysis --input ./record.jpg --consent --model ./efficientdet_lite0.tflite --region 0,48,63,93 --confirm-paid-cloud
```

Choose a single JPEG or PNG.

Use a well-lit still image and mark the crib region in left, top, right, bottom image percentages. Inspect each candidate box in the original still. A dark or overexposed region requests a clearer photo. The output concerns bear-shaped plush toys in the selected frame. Install `python3 -m pip install -r requirements.txt` and prepare [EfficientDet-Lite0](https://storage.googleapis.com/mediapipe-models/object_detector/efficientdet_lite0/float32/1/efficientdet_lite0.tflite), SHA-256 `40338edf5ec70d43e318b0a716a84d4564cd1802759a7a07170c7e43796dbf58`.

使用光线充足的单张照片，按左、上、右、下百分比框选床内区域。结果给出候选框，须回看照片确认。画面过暗或过曝时可重新拍摄。功能只复核选区中的熊形毛绒玩具。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
