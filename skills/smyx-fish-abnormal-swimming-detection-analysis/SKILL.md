---
name: "smyx-fish-abnormal-swimming-detection-analysis"
version: "1.1.2"
license: "MIT-0"
displayName: "Aquarium Swimming Posture Review | 鱼缸游动姿态复核"
description: "Review a fixed-camera aquarium clip for visible fish posture, swimming direction and turns. | 复核固定机位鱼缸片段中可见的鱼体姿态、游动方向和转身。"
metadata:
  processing-mode: signed-openapi-video
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
      env: [SMYX_OPENAPI_ACCESS_KEY, SMYX_OPENAPI_SECRET_KEY]
    primaryEnv: SMYX_OPENAPI_SECRET_KEY
---

# Aquarium Swimming Posture Review | 鱼缸游动姿态复核

Use a fixed camera showing the fish and aquarium reference points. Review visible movement and posture, including a side tilt when it is clear. Recheck unclear cases with a longer, uninterrupted view.

使用固定机位，拍清鱼体和鱼缸参照物。复核可见移动及体位，包括清楚可见的侧倾。画面不清时用连续长片段再次核对。

Run from the installed skill folder with Python 3.9 or later. Use a Life Emergence OpenAPI account and set `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` in the command environment. Inform the user which clip will be sent and get their explicit approval for the transfer. Use an MP4 of 3–60 seconds, up to 20 MiB.

在安装目录使用 Python 3.9 或更新版本运行。在命令环境设置生命涌现 OpenAPI 账号的 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。说明要传输的片段，经用户明确同意后提交。支持 3 至 60 秒、不超过 20 MiB 的 MP4。

```sh
python3 -m scripts.smyx_fish_abnormal_swimming_detection_analysis --input ./clip.mp4 --consent
```

Requests use the account’s Life Emergence OpenAPI analysis quota.

用量计入账号的生命涌现 OpenAPI 分析额度。

The result contains two text fields, `观察` for visible evidence and `待核实` for limits or details to review. [Privacy and data handling](PRIVACY.md)

结果包含「观察」与「待核实」两个文本字段，分别记录可见证据及需要复核的事项。 [隐私和数据处理](PRIVACY.md)
