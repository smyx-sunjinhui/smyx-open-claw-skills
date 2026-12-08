---
name: "smyx-crop-specific-disease-analysis"
version: "1.1.0"
license: "Apache-2.0"
displayName: "Crop Surface Mark Review | 作物表面斑痕观察"
description: "Review close-up crop footage for visible surface marks and their location on the plant. | 复核农作物近景中可见的斑痕，以及斑痕所在部位。"
metadata:
  processing-mode: signed-openapi-video
  retention-policy: default-discard-one-month-max
---

# Crop Surface Mark Review | 作物表面斑痕观察

Show the relevant leaf, stem or fruit under even light. Describe the color and position of visible marks and check whether shadows, water or dirt explain them. Use the observations when comparing field samples.

在均匀光线下拍摄目标叶、茎或果实。记录斑痕的颜色和部位，并核对是否有阴影、水滴或尘土干扰。结果用于田间样本对比。

Run from the installed skill folder with Python 3.9 or later. Use a Life Emergence OpenAPI account and set `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` in the command environment. Inform the user which clip will be sent and get their explicit approval for the transfer. Use an MP4 of 3–60 seconds, up to 20 MiB.

在安装目录使用 Python 3.9 或更新版本运行。在命令环境设置生命涌现 OpenAPI 账号的 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。说明要传输的片段，经用户明确同意后提交。支持 3 至 60 秒、不超过 20 MiB 的 MP4。

```sh
python -m scripts.smyx_crop_specific_disease_analysis --input ./clip.mp4 --consent
```

The result contains two text fields, `观察` for visible evidence and `待核实` for limits or details to review. [Privacy and data handling](PRIVACY.md)

结果包含「观察」与「待核实」两个文本字段，分别记录可见证据及需要复核的事项。 [隐私和数据处理](PRIVACY.md)
