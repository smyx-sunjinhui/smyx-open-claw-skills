---
name: pet-body-health-analysis
version: 1.0.28
license: MIT-0
displayName: Pet Body View Completeness | 宠物体表画面覆盖复核
description: Review whether a selected image shows the pet’s torso, or only a head or a partial view. | 复核选定宠物画面是否包含清晰躯干，还是仅有头部或局部。
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Pet Body View Completeness | 宠物体表画面覆盖复核

Review whether a selected image shows the pet’s torso, or only a head or a partial view. 复核选定宠物画面是否包含清晰躯干，还是仅有头部或局部。

Use Python 3.11 or newer and one of the supported formats, JPEG, PNG, WebP, MP4, MOV, AVI. Install Ollama and the model before selecting media. Obtain explicit approval to read the selected files. Run the command from the installed skill directory.

使用 Python 3.11 或更高版本，支持 JPEG, PNG, WebP, MP4, MOV, AVI。 选片前安装 Ollama 和模型。 读取所选素材前先取得本次明确同意，从技能安装目录运行。

```sh
python -m pip install -r requirements.txt
ollama pull qwen3-vl:2b-instruct
python -m scripts.pet_body_health_analysis --input ./clip.mp4 --consent
```

For repeat comparisons use the same distance, background and camera height. 持续对比时使用相同距离、背景和拍摄高度。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
