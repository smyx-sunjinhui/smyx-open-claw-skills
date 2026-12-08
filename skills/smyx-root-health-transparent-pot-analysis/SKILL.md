---
name: smyx-root-health-transparent-pot-analysis
version: 1.0.26
license: MIT-0
displayName: Root Visibility Through Container | 容器内根系可见性复核
description: Review the lower area of an authorized photograph for visible root strands or blocked visibility. | 复核授权照片所选区域内是否看得见根须，以及容器或介质是否遮挡。
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Root Visibility Through Container | 容器内根系可见性复核

Review the lower area of an authorized photograph for visible root strands or blocked visibility. 复核授权照片所选区域内是否看得见根须，以及容器或介质是否遮挡。

Use Python 3.11 or newer and one of the supported formats, JPEG, PNG, WebP, MP4, MOV, AVI. Install Ollama and the model before selecting media. Obtain explicit approval to read the selected files. Run the command from the installed skill directory.

使用 Python 3.11 或更高版本，支持 JPEG, PNG, WebP, MP4, MOV, AVI。 选片前安装 Ollama 和模型。 读取所选素材前先取得本次明确同意，从技能安装目录运行。

```sh
python -m pip install -r requirements.txt
ollama pull qwen3-vl:2b-instruct
python -m scripts.smyx_root_health_transparent_pot_analysis --input ./clip.mp4 --consent --region 10 10 90 90
```

Check a closer view of the root zone to compare strand color or longer-term changes. 根须颜色和变化请结合根区近照与后续同角度记录。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
