---
name: "smyx-frog-skin-moisture-assessment-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Frog Surface Appearance Review | 蛙体表色泽与反光复核"
description: "Review visible frog skin color, texture and reflections in a close selected clip. | 在用户选择的近景画面中复核蛙体表可见色泽、纹理与反光。"
metadata:
  processing-mode: signed-openapi-video
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
      env: [SMYX_OPENAPI_ACCESS_KEY, SMYX_OPENAPI_SECRET_KEY]
    primaryEnv: SMYX_OPENAPI_SECRET_KEY
---

# Frog Surface Appearance Review | 蛙体表色泽与反光复核

Use a clear view with even lighting. Describe a visible highlight and the corresponding area of the frog when discernible.

用光照均匀的近景拍摄。记录能辨认的颜色和纹理，反光时描述具体部位。

Run from the installation directory with Python 3.9 or newer. Set `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for a Life Emergence OpenAPI account. Ask for consent to upload the selected MP4 for this analysis. Use a 3–60 second MP4 up to 20 MiB. Requests consume the account's OpenAPI analysis quota.

在安装目录使用 Python 3.9 或更新版本运行。通过环境变量 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY` 设置生命涌现 OpenAPI 账号。取得用户对本次上传的明确同意后再提交。支持 3 至 60 秒且不超过 20 MiB 的 MP4，分析使用账号额度。

```sh
python3 -m scripts.smyx_frog_skin_moisture_assessment_analysis --input ./clip.mp4 --consent
```

Read the visible evidence in `观察` and any missing evidence in `待核实`. [Privacy and data handling](PRIVACY.md)

从「观察」查看可见证据，从「待核实」查看需要进一步复核的内容。 [隐私和数据处理](PRIVACY.md)
