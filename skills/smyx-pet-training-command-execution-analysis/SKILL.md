---
name: smyx-pet-training-command-execution-analysis
version: 1.0.25
license: MIT-0
displayName: Dog Training Pose Review | 犬只训练姿势复核
description: Review a dog’s visible sit, down or stand pose alongside training timestamps. | 复核选定犬只画面中可见的坐、卧或站姿，与训练记录时点对照。
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Dog Training Pose Review | 犬只训练姿势复核

Review a dog’s visible sit, down or stand pose alongside training timestamps. 复核选定犬只画面中可见的坐、卧或站姿，与训练记录时点对照。

Use Python 3.11 or newer and one of the supported formats, JPEG, PNG, WebP, MP4, MOV, AVI. Install Ollama and the model before selecting media. Obtain explicit approval to read the selected files. Run the command from the installed skill directory.

使用 Python 3.11 或更高版本，支持 JPEG, PNG, WebP, MP4, MOV, AVI。 选片前安装 Ollama 和模型。 读取所选素材前先取得本次明确同意，从技能安装目录运行。

```sh
python -m pip install -r requirements.txt
ollama pull qwen3-vl:2b-instruct
python -m scripts.smyx_pet_training_command_execution_analysis --input ./clip.mp4 --consent
```

Compare with the trainer’s cue time. An isolated frame cannot determine how long the posture was held. 对照训练记录中的指令时点，保持时长需结合连续画面。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
