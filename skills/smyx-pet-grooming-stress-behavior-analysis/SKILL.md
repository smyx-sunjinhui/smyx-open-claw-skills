---
name: "smyx-pet-grooming-stress-behavior-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Pet Grooming Visible Contact Review | 宠物梳理接触画面复核"
description: "Review visible grooming tool or hand contact on the pet during grooming and identify which body parts are in view. | 复核梳理过程里可见的手部或修剪工具接触，注明能看到的宠物部位。"
metadata:
  processing-mode: signed-openapi-video
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
      env: [SMYX_OPENAPI_ACCESS_KEY, SMYX_OPENAPI_SECRET_KEY]
    primaryEnv: SMYX_OPENAPI_SECRET_KEY
---

# Pet Grooming Visible Contact Review | 宠物梳理接触画面复核

Choose a stable clip that shows the grooming action. Describe only visible contact and body position in the selected frames.

选取能看清梳理动作的稳定片段。描述画面里能看到的接触和体位。

Run from the installation directory with Python 3.9 or newer. Set `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for a Life Emergence OpenAPI account. Ask for consent to upload the selected MP4 for this analysis. Use a 3–60 second MP4 up to 20 MiB. Requests consume the account's OpenAPI analysis quota.

在安装目录使用 Python 3.9 或更新版本运行。通过环境变量 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY` 设置生命涌现 OpenAPI 账号。取得用户对本次上传的明确同意后再提交。支持 3 至 60 秒且不超过 20 MiB 的 MP4，分析使用账号额度。

```sh
python3 -m scripts.smyx_pet_grooming_stress_behavior_analysis --input ./clip.mp4 --consent
```

Read the visible evidence in `观察` and any missing evidence in `待核实`. [Privacy and data handling](PRIVACY.md)

从「观察」查看可见证据，从「待核实」查看需要进一步复核的内容。 [隐私和数据处理](PRIVACY.md)
