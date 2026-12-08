---
name: "smyx-pet-oral-snapshot-gum-redness-analysis"
version: "1.2.0"
license: "Apache-2.0"
displayName: "Pet Oral Surface View | 宠物可见口腔外观复核"
description: "Review safely captured pet footage for visible teeth, gum color and lighting. | 从安全拍摄的宠物口部画面复核可见牙齿、牙龈颜色和光线。"
metadata:
  processing-mode: signed-openapi-video
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
      env: [SMYX_OPENAPI_ACCESS_KEY, SMYX_OPENAPI_SECRET_KEY]
    primaryEnv: SMYX_OPENAPI_SECRET_KEY
---

# Pet Oral Surface View | 宠物可见口腔外观复核

Use a naturally visible mouth view without forcing the mouth open. Report visible areas and whether the lighting permits a color comparison.

使用宠物自然露出的口部画面。记录能看清的部位，评估光照是否允许比较颜色。

Run from the installation directory with Python 3.9 or newer. Set `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for a Life Emergence OpenAPI account. Ask for consent to upload the selected MP4 for this analysis. Use a 3–60 second MP4 up to 20 MiB. Requests consume the account's OpenAPI analysis quota.

在安装目录使用 Python 3.9 或更新版本运行。通过环境变量 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY` 设置生命涌现 OpenAPI 账号。取得用户对本次上传的明确同意后再提交。支持 3 至 60 秒且不超过 20 MiB 的 MP4，分析使用账号额度。

```sh
python3 -m scripts.smyx_pet_oral_snapshot_gum_redness_analysis --input ./clip.mp4 --consent
```

Read the visible evidence in `观察` and any missing evidence in `待核实`. [Privacy and data handling](PRIVACY.md)

从「观察」查看可见证据，从「待核实」查看需要进一步复核的内容。 [隐私和数据处理](PRIVACY.md)
