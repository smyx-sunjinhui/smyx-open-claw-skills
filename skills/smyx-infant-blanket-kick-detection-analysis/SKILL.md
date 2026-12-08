---
name: "smyx-infant-blanket-kick-detection-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Cover Marker Movement Review | 织物色标移动时点复核"
description: "Locate movement of a single visible colored cover marker across adjacent frames. | 根据相邻画面间同一可见织物色标的位置变化，标记移动回看时点。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Cover Marker Movement Review | 织物色标移动时点复核

Locate movement of a single visible colored cover marker across adjacent frames.

根据相邻画面间同一可见织物色标的位置变化，标记移动回看时点。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected MP4 file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 MP4 文件。

```sh
python3 -m scripts.smyx_infant_blanket_kick_detection_analysis --input ./record.mp4 --consent --marker-color blue --region 0,0,100,100 --minimum-shift-pct 20
```

Choose a local video clip.

固定机位并选出标记所在范围。仅在相邻采样均可见同一色标时比较区域内位置。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
