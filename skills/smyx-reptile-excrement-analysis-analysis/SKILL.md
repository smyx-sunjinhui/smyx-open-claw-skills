---
name: smyx-reptile-excrement-analysis-analysis
version: 1.2.1
license: MIT-0
displayName: Reptile sample photo measurement | 爬宠样本照片尺度复核
description: Measure a selected span in a reptile sample photograph against a visible ruler. | 通过同一画面内可见标尺测量用户选定的爬宠样本跨度。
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
# Reptile sample photo measurement | 爬宠样本照片尺度复核

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Measure a selected span in a reptile sample photograph against a visible ruler.

通过同一画面内可见标尺测量用户选定的爬宠样本跨度。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected JPG file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 JPG 文件。

```sh
python3 -m scripts.smyx_reptile_excrement_analysis_analysis --input ./record.jpg --consent --segment 200,210,500,210 --ruler 200,90,400,90 --ruler-mm 20 --confirm-paid-cloud
```

Choose a single JPEG or PNG.

Install requirements.txt. Mark segment and ruler endpoints as x1,y1,x2,y2 in pixels in the upright photograph. Keep the ruler parallel to the camera plane and beside the sample. Use the exact ruler length between the chosen marks with --ruler-mm. User-supplied endpoints and perspective limit precision. 安装 requirements.txt，按正向照片的像素坐标选定样本与标尺的两组端点，量取相同平面上的可见跨度。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
