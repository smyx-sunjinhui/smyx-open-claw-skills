---
name: "smyx-farrowing-hatching-monitoring-analysis"
version: "1.1.0"
license: "Apache-2.0"
displayName: "Livestock and Poultry Birth Scene Review | 畜禽新生场景回看"
description: "Review a farm clip for visible newborn animals and their position within the camera's view. | 回看农场片段中可见的新生畜禽及其在镜头范围内的位置。"
metadata:
  processing-mode: signed-openapi-video
  retention-policy: default-discard-one-month-max
---

# Livestock and Poultry Birth Scene Review | 畜禽新生场景回看

Use a wide and stable shot of the pen or incubator. Describe visible newborn animals and location within the shot, taking any occlusion into account. Check the rest of the scene separately.

使用覆盖栏舍或孵化器的稳定机位。记录画面内可见的新生动物及其位置，注明遮挡。镜头外的情况需人工确认。

Run from the installed skill folder with Python 3.9 or later. Use a Life Emergence OpenAPI account and set `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` in the command environment. Inform the user which clip will be sent and get their explicit approval for the transfer. Use an MP4 of 3–60 seconds, up to 20 MiB.

在安装目录使用 Python 3.9 或更新版本运行。在命令环境设置生命涌现 OpenAPI 账号的 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。说明要传输的片段，经用户明确同意后提交。支持 3 至 60 秒、不超过 20 MiB 的 MP4。

```sh
python -m scripts.smyx_farrowing_hatching_monitoring_analysis --input ./clip.mp4 --consent
```

The result contains two text fields, `观察` for visible evidence and `待核实` for limits or details to review. [Privacy and data handling](PRIVACY.md)

结果包含「观察」与「待核实」两个文本字段，分别记录可见证据及需要复核的事项。 [隐私和数据处理](PRIVACY.md)
