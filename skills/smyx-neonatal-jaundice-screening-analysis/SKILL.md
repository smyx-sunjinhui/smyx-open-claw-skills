---
name: smyx-neonatal-jaundice-screening-analysis
version: "1.2.2"
license: MIT-0
displayName: Paired photo color and lighting review | 两次照片颜色与光照对照
description: Compare selected color patches in two guardian-approved photos with a neutral reference visible in
  both | 对照两张已获监护人同意的照片中所选区域颜色，每张均需可见中性参照区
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
# Paired photo color and lighting review | 两次照片颜色与光照对照

## 首次试用 | First run

在解压目录使用 Python 3.11+，运行 python3 -IB start.py --lang zh。Windows 可用 Start.cmd，macOS 可用 Start.command，Linux 可用 sh start.sh。通用测试素材，仅检查文件格式和尺寸或时长，不执行模型分析。样例不需要账号，不占额度。每位用户有 10 次免费额度。用前请核对 OpenAPI 账号余额和数据范围，超出免费额度按账号规则计费。

Run python3 -IB start.py --lang en from the extracted folder with Python 3.11+. On Windows use Start.cmd, on macOS Start.command and on Linux sh start.sh. Generic test media. Check format and dimensions or duration only. No model inference. The included example needs no account and uses no credits. Each user gets 10 free uses. Check your OpenAPI balance and the data to be sent before each run. Account rates apply after the free allowance.

试用指令示例 · 帮我试用「两次照片颜色与光照对照」。只运行随包样例并用中文解释结果和限制。需要我的文件、安装依赖或使用云额度前，逐项征得我的同意。

Example request · Try Paired photo color and lighting review using only its bundled example. Explain the result and its limits in English. Ask me first before opening my files, installing anything or using cloud credits.

正式使用前运行 python3 start.py --check。需要安装依赖时，经同意后运行 python3 start.py --setup。仅在本次明确授权后使用 python3 start.py --run，逐项核对参数、文件及云端用量。请勿在聊天中提供密钥。

Before live use, check dependencies with python3 start.py --check. Install them only with permission via python3 start.py --setup. Use python3 start.py --run interactively and confirm parameters, file access and cloud use each time. Keep secrets out of chat.


## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Run with Python 3.11 or later from the installation directory after obtaining explicit approval to read the selected files.

从安装目录使用 Python 3.11 或更高版本运行。读取所选文件前，取得用户本次明确同意。

```sh
python3 -m scripts.smyx_neonatal_jaundice_screening_analysis --input ./current.jpg --baseline ./baseline.jpg --region 15,25,35,42 --neutral 60,50,75,68 --consent --confirm-paid-cloud
```

Install the bundled requirements. Choose authorized JPEG, PNG or WebP images taken with the same framing, settings and light, with the same neutral card visible. Use two non-overlapping percentage rectangles for the target and neutral reference, in visual orientation (left,top,right,bottom).

安装包内依赖。选择机位、相机设置和光照一致的已授权 JPEG、PNG 或 WebP，且照片均能看到同一块中性参照卡。按显示方向指定目标区和不重叠的参照区，坐标为左、上、右、下的百分比。

The output reports median decoded RGB. It reports a change in reference-relative RGB only when both reference patches are usable and sufficiently consistent. This fits a visual documentation workflow. Results do not evaluate jaundice or other health conditions.

结果报告解码后的 RGB 中位数。两次参照区均可用且足够一致时，才报告相对参照区的颜色变化。结果用于整理影像记录，不评估黄疸或其他健康情况。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
