---
name: smyx-poop-clean-trigger-analysis
version: 1.2.1
license: MIT-0
displayName: Surface Change and Cleaning Review | 地面新出现暗区清理复核
description: Compare a manually selected area with a clean reference from the same fixed view and mark when a dark
  change merits manual review. | 与同机位的干净参考照片对照，在指定区域出现达到面积阈值的较暗变化时提示人工复核。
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
# Surface Change and Cleaning Review | 地面新出现暗区清理复核

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Compare a manually selected area with a clean reference from the same fixed view and mark when a dark change merits manual review.

与同机位的干净参考照片对照，在指定区域出现达到面积阈值的较暗变化时提示人工复核。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected JPG file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 JPG 文件。

```sh
python3 -m scripts.smyx_poop_clean_trigger_analysis --input ./record.jpg --consent --reference ./reference.jpg --region 15,20,88,80 --min-darkening 35 --area-threshold-pct 12 --confirm-paid-cloud
```

Choose a single JPEG or PNG.

Run `python3 -m pip install -r requirements.txt`. Both photographs must use the same frame size, position and similar lighting. Keep at least 10% of the unchanged surface outside the region for the lighting comparison.

同意后读取本机的参考和当前两张照片。照片需同机位同构图，框外至少留 10% 的未变化区域，用来检查光照。输出暗区面积比例和复核提示。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
