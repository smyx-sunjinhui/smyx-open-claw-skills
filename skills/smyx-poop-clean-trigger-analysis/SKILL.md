---
name: "smyx-poop-clean-trigger-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Surface Change and Cleaning Review | 地面新出现暗区清理复核"
description: "Compare a manually selected area with a clean reference from the same fixed view and mark when a dark change merits manual review. | 与同机位的干净参考照片对照，在指定区域出现达到面积阈值的较暗变化时提示人工复核。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Surface Change and Cleaning Review | 地面新出现暗区清理复核

Compare a manually selected area with a clean reference from the same fixed view and mark when a dark change merits manual review.

与同机位的干净参考照片对照，在指定区域出现达到面积阈值的较暗变化时提示人工复核。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected JPG file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 JPG 文件。

```sh
python3 -m scripts.smyx_poop_clean_trigger_analysis --input ./record.jpg --consent --reference ./reference.jpg --region 15,20,88,80 --min-darkening 35 --area-threshold-pct 12
```

Choose a single JPEG or PNG.

Run `python3 -m pip install -r requirements.txt`. Both photographs must use the same frame size, position and similar lighting. Keep at least 10% of the unchanged surface outside the region for the lighting comparison.

同意后读取本机的参考和当前两张照片。照片需同机位同构图，框外至少留 10% 的未变化区域，用来检查光照。输出暗区面积比例和复核提示。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
