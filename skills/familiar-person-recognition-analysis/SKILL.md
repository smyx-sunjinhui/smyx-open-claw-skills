---
name: familiar-person-recognition-analysis
version: "1.2.2"
license: MIT-0
displayName: Approved portrait reference comparison | 已授权的熟人照片比对
description: Compare one approved adult portrait with an explicitly selected local reference set and return a supplied
  reference label only for a clear match. | 将已授权的成人照片与本次选定的本机参考照片比对，只有明确匹配时才返回调用者提供的参考代号。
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
# Approved portrait reference comparison | 已授权的熟人照片比对

## 首次试用 | First run

在解压目录使用 Python 3.11+，运行 python3 -IB start.py --lang zh。Windows 可用 Start.cmd，macOS 可用 Start.command，Linux 可用 sh start.sh。通用测试素材，仅检查文件格式和尺寸或时长，不执行模型分析。样例不需要账号，不占额度。每位用户有 10 次免费额度。用前请核对 OpenAPI 账号余额和数据范围，超出免费额度按账号规则计费。

Run python3 -IB start.py --lang en from the extracted folder with Python 3.11+. On Windows use Start.cmd, on macOS Start.command and on Linux sh start.sh. Generic test media. Check format and dimensions or duration only. No model inference. The included example needs no account and uses no credits. Each user gets 10 free uses. Check your OpenAPI balance and the data to be sent before each run. Account rates apply after the free allowance.

试用指令示例 · 帮我试用「已授权的熟人照片比对」。只运行随包样例并用中文解释结果和限制。需要我的文件、安装依赖或使用云额度前，逐项征得我的同意。

Example request · Try Approved portrait reference comparison using only its bundled example. Explain the result and its limits in English. Ask me first before opening my files, installing anything or using cloud credits.

正式使用前运行 python3 start.py --check。需要安装依赖时，经同意后运行 python3 start.py --setup。仅在本次明确授权后使用 python3 start.py --run，逐项核对参数、文件及云端用量。请勿在聊天中提供密钥。

Before live use, check dependencies with python3 start.py --check. Install them only with permission via python3 start.py --setup. Use python3 start.py --run interactively and confirm parameters, file access and cloud use each time. Keep secrets out of chat.


## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Use Python 3.11 or later in the installation directory. Install the bundled requirements. Obtain approval for this comparison from each adult shown in the probe and reference photos. Choose clear, single-adult JPEG, PNG or WebP portraits with a frontal or moderately angled view.

在安装目录使用 Python 3.11 或更高版本，安装包内依赖。请在运行前取得待比较照片和参考照片中每位成人对本次比对的明确同意。选用单人、清晰、正面或小幅侧转的 JPEG、PNG 或 WebP。

Download the official [YuNet detector](https://huggingface.co/opencv/face_detection_yunet/resolve/main/face_detection_yunet_2023mar.onnx) and [SFace INT8 recognizer](https://huggingface.co/opencv/face_recognition_sface/resolve/main/face_recognition_sface_2021dec_int8.onnx) once. Supply their local paths on each run. The command verifies the exact model files.

从上述来源下载模型，在命令中指定本机文件路径，运行前会校验模型文件。

```sh
python3 -m scripts.familiar_person_recognition_analysis --input ./approved.jpg --confirm-paid-cloud \
  --reference reference-a ./reference-a.jpg --reference reference-b ./reference-b.jpg \
  --detector ./face_detection_yunet_2023mar.onnx \
  --recognizer ./face_recognition_sface_2021dec_int8.onnx --consent
```

Select up to eight reference labels and up to three reference photos per label. Use short non-identifying labels. Repeat a label to supply another approved photo of the same adult. The result is a match, no match within the supplied set, or uncertain when views or comparisons are inadequate. Use it for review of the selected photos.

最多选择 8 个参考代号，每个代号最多 3 张照片。用简短代号，同一成人有多张照片时重复同一个代号。结果包括匹配、在所选参考集中未匹配、或因画面和比对证据不足而无法确认。适用范围是本次所选的照片。

A clear match includes the reference label. 标签仅在明确匹配时返回。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
