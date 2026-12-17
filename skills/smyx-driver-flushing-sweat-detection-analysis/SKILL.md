---
name: smyx-driver-flushing-sweat-detection-analysis
version: 1.2.1
license: MIT-0
displayName: Portrait patch color comparison | 同机位肖像色样对照
description: Compare the calibrated red channel share in the same selected patch in two aligned portraits. | 比较两张同机位肖像的同一区域经灰色参照校正后的红通道占比。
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
# Portrait patch color comparison | 同机位肖像色样对照

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Compare the calibrated red channel share in the same selected patch in two aligned portraits.

比较两张同机位肖像的同一区域经灰色参照校正后的红通道占比。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected JPG file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 JPG 文件。

```sh
python3 -m scripts.smyx_driver_flushing_sweat_detection_analysis --input ./record.jpg --consent --reference ./baseline.jpg --region 46,13,54,16 --neutral-region 4,90,18,96 --confirm-paid-cloud
```

Choose a single JPEG or PNG.

Install requirements.txt and obtain approval for both files. Use tripod-aligned photos of the same consenting subject with matching exposure and the same matte gray card. Use the same cheek or forehead patch in both pictures. The result describes visible color under the selected reference. 安装 requirements.txt，两张照片都须经用户同意。相同机位、构图和曝光下拍摄，将同一灰卡放在对应位置。输出仅用于比对所选区域的照片色差。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
