---
name: human-emotion-recognition-analysis
version: 1.2.1
license: MIT-0
displayName: Visible bilateral mouth-corner movement review | 照片双侧嘴角上扬复核
description: Review whether both corners of the mouth appear raised in a selected and explicitly authorized adult
  portrait | 复核本人或明确授权的成人照片中双侧嘴角是否可见上扬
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
# Visible bilateral mouth-corner movement review | 照片双侧嘴角上扬复核

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Review whether both corners of the mouth appear raised in a selected and explicitly authorized adult portrait

复核本人或明确授权的成人照片中双侧嘴角是否可见上扬

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected JPG file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 JPG 文件。

```sh
python3 -m scripts.human_emotion_recognition_analysis --input ./record.jpg --consent --model ./face_landmarker.task --region 0,0,100,100 --confirm-paid-cloud
```

Choose a single JPEG or PNG.

Choose a front or slightly turned view of one adult with the lower face unobstructed. Select the visible face in left, top, right, bottom image percentages. Results describe facial geometry and model confidence for visual review. Install `python3 -m pip install -r requirements.txt` and prepare the local [Face Landmarker task](https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task), SHA-256 `64184e229b263107bc2b804c6625db1341ff2bb731874b0bcc2fe6544e0bc9ff`.

使用单名成人正面或轻微侧转、下半脸无遮挡的照片。按左、上、右、下百分比选择面部。输出仅描述双侧嘴角的可见几何动作和模型系数，供人工回看。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
