---
name: smyx-infant-blanket-kick-detection-analysis
version: 1.2.1
license: MIT-0
displayName: Cover Marker Movement Review | 织物色标移动时点复核
description: Locate movement of a single visible colored cover marker across adjacent frames. | 根据相邻画面间同一可见织物色标的位置变化，标记移动回看时点。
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
# Cover Marker Movement Review | 织物色标移动时点复核

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Locate movement of a single visible colored cover marker across adjacent frames.

根据相邻画面间同一可见织物色标的位置变化，标记移动回看时点。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected MP4 file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 MP4 文件。

```sh
python3 -m scripts.smyx_infant_blanket_kick_detection_analysis --input ./record.mp4 --consent --marker-color blue --region 0,0,100,100 --minimum-shift-pct 20 --confirm-paid-cloud
```

Choose a local video clip.

固定机位并选出标记所在范围。仅在相邻采样均可见同一色标时比较区域内位置。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
