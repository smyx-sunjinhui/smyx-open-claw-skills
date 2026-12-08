---
name: "smyx-plant-leaf-disease-identification-analysis"
version: "1.2.0"
license: "Apache-2.0"
displayName: "Leaf Surface Mark Review | 叶片表面斑痕观察"
description: "Review visible leaf spots, edge discoloration and which part of the leaf is affected. | 复核叶片斑点、边缘变色与可见部位。"
metadata:
  processing-mode: signed-openapi-video
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
      env: [SMYX_OPENAPI_ACCESS_KEY, SMYX_OPENAPI_SECRET_KEY]
    primaryEnv: SMYX_OPENAPI_SECRET_KEY
---

# Leaf Surface Mark Review | 叶片表面斑痕观察

Use a close view of one leaf under even lighting. Record the location and color of a visible mark and ask for another angle when shadow or glare obscures it.

在均匀光线下对准一片叶子。记录可见斑痕的位置和颜色，被遮挡或反光时请换角度复查。

Run from the installation directory with Python 3.9 or newer. Set `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for a Life Emergence OpenAPI account. Ask for consent to upload the selected MP4 for this analysis. Use a 3–60 second MP4 up to 20 MiB. Requests consume the account's OpenAPI analysis quota.

在安装目录使用 Python 3.9 或更新版本运行。通过环境变量 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY` 设置生命涌现 OpenAPI 账号。取得用户对本次上传的明确同意后再提交。支持 3 至 60 秒且不超过 20 MiB 的 MP4，分析使用账号额度。

```sh
python3 -m scripts.smyx_plant_leaf_disease_identification_analysis --input ./clip.mp4 --consent
```

Read the visible evidence in `观察` and any missing evidence in `待核实`. [Privacy and data handling](PRIVACY.md)

从「观察」查看可见证据，从「待核实」查看需要进一步复核的内容。 [隐私和数据处理](PRIVACY.md)
