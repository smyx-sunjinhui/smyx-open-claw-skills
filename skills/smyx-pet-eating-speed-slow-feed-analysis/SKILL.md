---
name: "smyx-pet-eating-speed-slow-feed-analysis"
version: "1.1.0"
license: "Apache-2.0"
displayName: "Pet Feeding Clip Review | 宠物进食过程回看"
description: "Review a pet-feeding clip for approaching food, mouth contact, and leaving the feeding area. | 复核宠物进食片段中靠近食物、口部接触和离开等动作。"
metadata:
  processing-mode: signed-openapi-video
  retention-policy: default-discard-one-month-max
---

# Pet Feeding Clip Review | 宠物进食过程回看

Keep the bowl and the pet's mouth visible. Compare the approach, contact and exit stages when the clip covers them. Record elapsed feeding time and food mass separately when quantities matter.

取景时让餐具和宠物口部保持可见。片段覆盖时，核对靠近、接触食物和离开三个过程。需要进食用时或食量时，另行记录连续时长及食物实测重量。

Run from the installed skill folder with Python 3.9 or later. Use a Life Emergence OpenAPI account and set `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` in the command environment. Inform the user which clip will be sent and get their explicit approval for the transfer. Use an MP4 of 3–60 seconds, up to 20 MiB.

在安装目录使用 Python 3.9 或更新版本运行。在命令环境设置生命涌现 OpenAPI 账号的 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。说明要传输的片段，经用户明确同意后提交。支持 3 至 60 秒、不超过 20 MiB 的 MP4。

```sh
python -m scripts.smyx_pet_eating_speed_slow_feed_analysis --input ./clip.mp4 --consent
```

The result contains two text fields, `观察` for visible evidence and `待核实` for limits or details to review. [Privacy and data handling](PRIVACY.md)

结果包含「观察」与「待核实」两个文本字段，分别记录可见证据及需要复核的事项。 [隐私和数据处理](PRIVACY.md)
