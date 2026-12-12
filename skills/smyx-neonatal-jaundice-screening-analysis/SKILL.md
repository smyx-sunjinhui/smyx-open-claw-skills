---
name: "smyx-neonatal-jaundice-screening-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Paired photo color and lighting review | 两次照片颜色与光照对照"
description: "Compare selected color patches in two guardian-approved photos with a neutral reference visible in both | 对照两张已获监护人同意的照片中所选区域颜色，每张均需可见中性参照区"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Paired photo color and lighting review | 两次照片颜色与光照对照

Run with Python 3.11 or later from the installation directory after obtaining explicit approval to read the selected files.

从安装目录使用 Python 3.11 或更高版本运行。读取所选文件前，取得用户本次明确同意。

```sh
python3 -m scripts.smyx_neonatal_jaundice_screening_analysis --input ./current.jpg --baseline ./baseline.jpg --region 15,25,35,42 --neutral 60,50,75,68 --consent
```

Install the bundled requirements. Choose authorized JPEG, PNG or WebP images taken with the same framing, settings and light, with the same neutral card visible. Use two non-overlapping percentage rectangles for the target and neutral reference, in visual orientation (left,top,right,bottom).

安装包内依赖。选择机位、相机设置和光照一致的已授权 JPEG、PNG 或 WebP，且照片均能看到同一块中性参照卡。按显示方向指定目标区和不重叠的参照区，坐标为左、上、右、下的百分比。

The output reports median decoded RGB. It reports a change in reference-relative RGB only when both reference patches are usable and sufficiently consistent. This fits a visual documentation workflow. Results do not evaluate jaundice or other health conditions.

结果报告解码后的 RGB 中位数。两次参照区均可用且足够一致时，才报告相对参照区的颜色变化。结果用于整理影像记录，不评估黄疸或其他健康情况。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
