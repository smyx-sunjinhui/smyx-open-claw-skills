---
name: "smyx-egg-incubation-monitoring-analysis"
version: "1.1.0"
license: "Apache-2.0"
displayName: "Egg Hatching Clip Review | 禽蛋出壳片段观察"
description: "Review a close-up egg clip for visible shell changes, pipping or a chick emerging. | 检查禽蛋近景中可见的蛋壳变化、破壳和雏鸟出壳情况。"
metadata:
  processing-mode: signed-openapi-video
  retention-policy: default-discard-one-month-max
---

# Egg Hatching Clip Review | 禽蛋出壳片段观察

Keep the same egg in frame. Describe the shell and any chick or visible change, using the order shown in the clip. Incubation duration and the condition inside a closed shell require separate records.

保持同一枚蛋在画面里。按画面顺序记录蛋壳、可见雏鸟和外观变化。孵化时长和封闭蛋壳内部状态需用另行采集的记录核实。

Run from the installed skill folder with Python 3.9 or later. Use a Life Emergence OpenAPI account and set `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` in the command environment. Inform the user which clip will be sent and get their explicit approval for the transfer. Use an MP4 of 3–60 seconds, up to 20 MiB.

在安装目录使用 Python 3.9 或更新版本运行。在命令环境设置生命涌现 OpenAPI 账号的 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。说明要传输的片段，经用户明确同意后提交。支持 3 至 60 秒、不超过 20 MiB 的 MP4。

```sh
python -m scripts.smyx_egg_incubation_monitoring_analysis --input ./clip.mp4 --consent
```

The result contains two text fields, `观察` for visible evidence and `待核实` for limits or details to review. [Privacy and data handling](PRIVACY.md)

结果包含「观察」与「待核实」两个文本字段，分别记录可见证据及需要复核的事项。 [隐私和数据处理](PRIVACY.md)
