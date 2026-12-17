---
name: tcm-constitution-recognition-analysis
version: 1.2.1
license: MIT-0
displayName: Photo appearance and lighting comparison | 照片外观与光照对照
description: Compare displayed colors in two manually selected regions of an authorized still photo | 对照授权照片中手动选定的目标区和光照参照区的显示颜色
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
# Photo appearance and lighting comparison | 照片外观与光照对照

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected file.

从安装目录使用 Python 3.11 或更高版本运行。读取所选文件前取得用户本次明确同意。

```sh
python3 -m scripts.tcm_constitution_recognition_analysis --input ./photo.jpg --consent --region 23,35,37,51 --reference 68,35,77,46 --confirm-paid-cloud
```

Install the bundled requirements. Choose JPEG, PNG or WebP. Select a target patch and a non-overlapping neutral reference patch under the same light. Coordinates are integer percentages from the visually oriented image, left,top,right,bottom.

安装包内依赖。选择 JPEG、PNG 或 WebP，在相同光照下选择目标区域和一个不重叠的中性参照区域。参照照片显示方向顺序填写左、上、右、下的整数百分比。

Read median RGB values and dark or bright pixel fractions for both patches. The difference is given in displayed RGB levels. A strongly colored or clipped reference is flagged for retaking the image. Camera processing and mixed lighting affect the values.

结果含两个区域的 RGB 中位数、暗部和亮部比例，以及显示 RGB 的差值。参照区偏色明显或暗部、亮部比例过高时会提示重拍。相机处理和混合光照会影响数值。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
