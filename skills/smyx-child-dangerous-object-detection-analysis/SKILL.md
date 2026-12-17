---
name: smyx-child-dangerous-object-detection-analysis
version: 1.2.2
license: MIT-0
displayName: Scissors Visibility Review | 照片中可见剪刀复核
description: Locate plausible scissors in a selected local photograph and return candidate regions. | 在已同意读取的本机照片中定位候选剪刀并提供区域。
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
# Scissors Visibility Review | 照片中可见剪刀复核

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Locate plausible scissors in a selected local photograph and return candidate regions.

在已同意读取的本机照片中定位候选剪刀并提供区域。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected JPG file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 JPG 文件。

```sh
python3 -m scripts.smyx_child_dangerous_object_detection_analysis --input ./record.jpg --consent --model ./efficientdet_lite0.tflite --confirm-paid-cloud
```

Choose a single JPEG or PNG.

Install dependencies from requirements.txt. Choose the [official EfficientDet-Lite0 model](https://storage.googleapis.com/mediapipe-models/object_detector/efficientdet_lite0/float32/1/efficientdet_lite0.tflite) and a clear, close photograph. Use the candidate boxes for inspection.

允许 JPEG、PNG 或 WebP。选用能完整看清剪刀的画面。小物件和遮挡需要人工查看。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
