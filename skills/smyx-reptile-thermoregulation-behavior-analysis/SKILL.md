---
name: smyx-reptile-thermoregulation-behavior-analysis
version: 1.0.27
license: MIT-0
displayName: Reptile Basking and Hiding Observation | 爬宠晒点与躲避观察
description: Review visible movement, hiding or resting in reptile footage. | 复核爬宠可见的移动、躲避或停留。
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
# Reptile Basking and Hiding Observation | 爬宠晒点与躲避观察

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Review visible movement, hiding or resting in reptile footage. 复核爬宠可见的移动、躲避或停留。

## Run locally | 本机运行

Install Python 3.11 or newer and Ollama. Download dependencies and the model before selecting the clip. Obtain the user's explicit approval for the selected local MP4, MOV or AVI. The command runs from the installed skill folder and samples up to four frames spaced four seconds apart near the start of the clip. It reviews visual information only.

准备 Python 3.11 或更高版本和 Ollama，选片前安装依赖和模型。仅处理用户本次明确同意使用的本机 MP4、MOV 或 AVI 文件。从已安装的技能目录执行，最多抽取片段开头间隔约四秒的四帧。不处理声音。

```sh
python -m pip install -r requirements.txt
ollama pull qwen3-vl:2b-instruct
python -m scripts.smyx_reptile_thermoregulation_behavior_analysis --input ./clip.mp4 --consent --confirm-paid-cloud
```

## Output | 输出

The JSON contains the observed category, the sample count and interval, and what needs review. If the model returns an unsupported response, the result explicitly asks for manual review. An unclear finding indicates insufficient visible evidence or a model response that needs review. Temperature, zone preference and longer behavior patterns need separate measurements.

JSON 包含观察类别、抽样帧数、间隔和待复核条件。画面证据不足时返回无法确认。模型回包异常时提示回看原片。体温、温区偏好和长期活动需另行测量。

[Privacy and local processing | 隐私和本机处理](PRIVACY.md)

## 样例与试用反馈 | Example and trial feedback

[中文样例](https://lifeemergence.com/skills/reptile-observation/?lang=zh-CN)。下载 10 秒定格样例，核对守宫位置与可见度。页面附人工参考和试用反馈。

[English example](https://lifeemergence.com/en/skills/reptile-observation/). Download the ten-second still clip to check the gecko’s location and visibility. The page includes human review notes and a trial feedback form.
