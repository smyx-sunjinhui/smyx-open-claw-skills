---
name: virtual-fence-intrusion-warning-analysis
version: 1.0.30
license: MIT-0
displayName: Selected Zone Entry and Exit Review | 选区进入与离开画面复核
description: Review sampled changes across a selected zone using a same-camera empty reference. | 使用同机位空画面作对照，复核选区的进入和离开时点。
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Selected Zone Entry and Exit Review | 选区进入与离开画面复核

Review sampled changes across a selected zone using a same-camera empty reference. 使用同机位空画面作对照，复核选区的进入和离开时点。

Use Python 3.11 or newer and one of the supported formats, MP4, MOV, AVI and a JPEG, PNG or WebP reference. Obtain explicit approval to read the selected files. Run the command from the installed skill directory.

使用 Python 3.11 或更高版本，支持 MP4, MOV, AVI and a JPEG, PNG or WebP reference。 读取所选素材前先取得本次明确同意，从技能安装目录运行。

```sh
python -m pip install -r requirements.txt
python -m scripts.virtual_fence_intrusion_warning_analysis --input ./zone.mp4 --empty-reference ./empty.jpg --region 30 20 70 90 --consent
```

Use the same fixed camera and lighting. Threshold transitions are sampled changes. Check the source clip for exact times and objects. 保持机位和照明一致。输出以抽样时点记录超过阈值和恢复的变化，具体对象和时间请回看原片。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
