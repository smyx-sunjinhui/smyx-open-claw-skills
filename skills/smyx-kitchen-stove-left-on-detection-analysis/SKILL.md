---
name: smyx-kitchen-stove-left-on-detection-analysis
version: 1.0.28
license: MIT-0
displayName: Gas Burner Blue Color Review | 燃气灶头蓝光复核
description: Measure distinctly blue areas in an image or clip of a selected gas burner. | 测量用户选定的燃气灶头画面中的可见蓝色区域。
metadata:
  processing-mode: signed-openapi-review
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      env:
      - SMYX_OPENAPI_ACCESS_KEY
      - SMYX_OPENAPI_SECRET_KEY
    primaryEnv: SMYX_OPENAPI_SECRET_KEY
---
# Gas Burner Blue Color Review | 燃气灶头蓝光复核

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Measure distinctly blue areas in an image or clip of a selected gas burner. 测量用户选定的燃气灶头画面中的可见蓝色区域。

Use Python 3.11 or newer. Supported formats are MP4, MOV, AVI, JPEG, PNG, or WebP. Ask for explicit approval to process the selected local file or files before running. Run from the installed skill directory.

使用 Python 3.11 或更高版本。支持 MP4, MOV, AVI, JPEG, PNG, or WebP。 在运行前取得用户对本次所选本机素材的明确同意，从技能安装目录执行。

```sh
python -m pip install -r requirements.txt
python -m scripts.smyx_kitchen_stove_left_on_detection_analysis --input ./burner.jpg --region 20 20 80 80 --consent --confirm-paid-cloud
```

Verify that the selection is a real gas burner. The result reports visible blue area fractions for the selected frames. Blue reflections or indicators can contribute. 先确认选区确实包含燃气灶头。结果给出抽样帧中的可见蓝色面积占比。蓝色反光或指示灯也会贡献占比，请在现场确认开关和阀门状态。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
