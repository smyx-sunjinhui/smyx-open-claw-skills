---
name: "sport-analysis"
version: "1.1.2"
license: "MIT-0"
displayName: "Sports Clip Review | 运动片段动作复核"
description: "Review a sports clip for visible actions such as a pass, a shot or a movement across the frame. | 复核运动片段中的可见动作，例如传球、投篮或移动方向。"
metadata:
  processing-mode: signed-openapi-video
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
      env: [SMYX_OPENAPI_ACCESS_KEY, SMYX_OPENAPI_SECRET_KEY]
    primaryEnv: SMYX_OPENAPI_SECRET_KEY
---

# Sports Clip Review | 运动片段动作复核

Select a clip that includes the player or the ball. Review visible movements and their sequence. Use calibrated footage for speed and continuous game records for scoring decisions.

选用能看清运动员或球的片段。回看可见动作及其顺序。速度用带标尺的记录核对，计分以连续比赛记录为准。

Run from the installed skill folder with Python 3.9 or later. Use a Life Emergence OpenAPI account and set `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` in the command environment. Inform the user which clip will be sent and get their explicit approval for the transfer. Use an MP4 of 3–60 seconds, up to 20 MiB.

在安装目录使用 Python 3.9 或更新版本运行。在命令环境设置生命涌现 OpenAPI 账号的 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。说明要传输的片段，经用户明确同意后提交。支持 3 至 60 秒、不超过 20 MiB 的 MP4。

```sh
python3 -m scripts.sport_analysis --input ./clip.mp4 --consent
```

Requests use the account’s Life Emergence OpenAPI analysis quota.

用量计入账号的生命涌现 OpenAPI 分析额度。

The result contains two text fields, `观察` for visible evidence and `待核实` for limits or details to review. [Privacy and data handling](PRIVACY.md)

结果包含「观察」与「待核实」两个文本字段，分别记录可见证据及需要复核的事项。 [隐私和数据处理](PRIVACY.md)
