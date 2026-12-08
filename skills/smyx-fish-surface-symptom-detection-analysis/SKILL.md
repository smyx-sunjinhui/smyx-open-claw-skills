---
name: smyx-fish-surface-symptom-detection-analysis
version: 1.0.14
license: MIT-0
displayName: Fish Surface View Review | 鱼体外观可见性复核
description: Review a selected fish view for visible flank and fin features. | 复核选定鱼体画面中鱼体侧面和鳍条的可见性。
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Fish Surface View Review | 鱼体外观可见性复核

Review a selected fish view for visible flank and fin features. 复核选定鱼体画面中鱼体侧面和鳍条的可见性。

Use Python 3.11 or newer and one of the supported formats, JPEG, PNG, WebP, MP4, MOV, AVI. Install Ollama and the model before selecting media. Obtain explicit approval to read the selected files. Run the command from the installed skill directory.

使用 Python 3.11 或更高版本，支持 JPEG, PNG, WebP, MP4, MOV, AVI。 选片前安装 Ollama 和模型。 读取所选素材前先取得本次明确同意，从技能安装目录运行。

```sh
python -m pip install -r requirements.txt
ollama pull qwen3-vl:2b-instruct
python -m scripts.smyx_fish_surface_symptom_detection_analysis --input ./clip.mp4 --consent
```

Check additional side photographs before describing marks or changes. 比较体表标记和变化时，请补同光线下的侧面近照。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
