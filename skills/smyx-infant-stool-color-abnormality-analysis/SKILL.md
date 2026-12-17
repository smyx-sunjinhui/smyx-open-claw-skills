---
name: smyx-infant-stool-color-abnormality-analysis
version: 1.2.2
license: MIT-0
displayName: Photograph Color Reference Review | 照片区域颜色与灰卡对照
description: Measure a selected sample color relative to a neutral gray patch captured in the same photograph. |
  用同一照片内的中性灰卡作参考，测量手动框选区域的相对颜色。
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
# Photograph Color Reference Review | 照片区域颜色与灰卡对照

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Measure a selected sample color relative to a neutral gray patch captured in the same photograph.

用同一照片内的中性灰卡作参考，测量手动框选区域的相对颜色。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected JPG file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 JPG 文件。

```sh
python3 -m scripts.smyx_infant_stool_color_abnormality_analysis --input ./record.jpg --consent --region 30,32,70,68 --neutral-region 68,5,95,19 --confirm-paid-cloud
```

Choose a single JPEG or PNG.

Install dependencies from requirements.txt. Choose the sample and a neutral gray reference using four integer coordinates in percent. Review the color record with the original lighting.

需要同光照、同照片内的中性灰参考。结果可用于记录外观色值。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
