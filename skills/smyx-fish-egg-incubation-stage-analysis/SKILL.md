---
name: "smyx-fish-egg-incubation-stage-analysis"
version: "1.2.0"
license: "Apache-2.0"
displayName: "Fish Egg Appearance Review | 鱼卵外观与孵化画面复核"
description: "Review fish egg close-ups for visible outlines, eye spots or hatching evidence. | 在鱼卵近景中核对卵粒轮廓、可见眼点及出壳线索。"
metadata:
  processing-mode: signed-openapi-video
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
      env: [SMYX_OPENAPI_ACCESS_KEY, SMYX_OPENAPI_SECRET_KEY]
    primaryEnv: SMYX_OPENAPI_SECRET_KEY
---

# Fish Egg Appearance Review | 鱼卵外观与孵化画面复核

Keep the same group in a close and steady view. Record only visible features such as translucent shells or eye spots. Use continuous footage to verify hatching time.

用稳定机位拍摄同一组卵粒的近景，记录可见的卵膜和眼点。出壳用连续画面核对。

Run from the installation directory with Python 3.9 or newer. Set `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for a Life Emergence OpenAPI account. Ask for consent to upload the selected MP4 for this analysis. Use a 3–60 second MP4 up to 20 MiB. Requests consume the account's OpenAPI analysis quota.

在安装目录使用 Python 3.9 或更新版本运行。通过环境变量 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY` 设置生命涌现 OpenAPI 账号。取得用户对本次上传的明确同意后再提交。支持 3 至 60 秒且不超过 20 MiB 的 MP4，分析使用账号额度。

```sh
python3 -m scripts.smyx_fish_egg_incubation_stage_analysis --input ./clip.mp4 --consent
```

Read the visible evidence in `观察` and any missing evidence in `待核实`. [Privacy and data handling](PRIVACY.md)

从「观察」查看可见证据，从「待核实」查看需要进一步复核的内容。 [隐私和数据处理](PRIVACY.md)
