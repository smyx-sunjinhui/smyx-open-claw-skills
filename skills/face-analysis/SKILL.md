---
name: face-analysis
version: 1.0.28
license: MIT-0
displayName: Face View Clarity Review | 面部画面可见性复核
description: Review whether a face is visible, occluded or poorly lit in approved media. | 记录用户授权画面中面部的可见情况、遮挡或光照。
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Face View Clarity Review | 面部画面可见性复核

Review whether a face is visible, occluded or poorly lit in approved media. 记录用户授权画面中面部的可见情况、遮挡或光照。

Use Python 3.11 or newer. Supported formats are MP4, MOV, AVI, JPEG, PNG, or WebP. Install Ollama and download the model before selecting media. Ask for explicit approval to process the selected local file or files before running. Run from the installed skill directory.

使用 Python 3.11 或更高版本。支持 MP4, MOV, AVI, JPEG, PNG, or WebP。 模型版需要安装 Ollama，并在选片前准备好模型。 在运行前取得用户对本次所选本机素材的明确同意，从技能安装目录执行。

```sh
python -m pip install -r requirements.txt
ollama pull qwen3-vl:2b-instruct
python -m scripts.face_analysis --input ./clip.mp4 --consent
```

Adjust exposure or framing if necessary and ask consent before using another image. 需要换片时先取得同意。光线或取景影响可见性时，可调整后重新拍摄。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
