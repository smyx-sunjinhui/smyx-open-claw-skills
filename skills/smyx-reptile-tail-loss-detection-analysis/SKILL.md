---
name: smyx-reptile-tail-loss-detection-analysis
version: 1.0.28
license: MIT-0
displayName: Reptile Tail Tip Shape Review | 爬宠尾尖形态复核
description: Inspect the visible tail tip for a continuous or divided silhouette. | 复核所选爬宠尾尖画面中的连续轮廓与分叉形态。
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
---

# Reptile Tail Tip Shape Review | 爬宠尾尖形态复核

Inspect the visible tail tip for a continuous or divided silhouette. 复核所选爬宠尾尖画面中的连续轮廓与分叉形态。

Use Python 3.11 or newer and one of the supported formats, JPEG, PNG, WebP, MP4, MOV, AVI. Install Ollama and the model before selecting media. Obtain explicit approval to read the selected files. Run the command from the installed skill directory.

使用 Python 3.11 或更高版本，支持 JPEG, PNG, WebP, MP4, MOV, AVI。 选片前安装 Ollama 和模型。 读取所选素材前先取得本次明确同意，从技能安装目录运行。

```sh
python -m pip install -r requirements.txt
ollama pull qwen3-vl:2b-instruct
python -m scripts.smyx_reptile_tail_loss_detection_analysis --input ./clip.mp4 --consent --region 10 10 90 90
```

Review another angle when the tip is hidden or overlaps the background. 尾尖遮挡或与背景重合时，请换角度复核。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
