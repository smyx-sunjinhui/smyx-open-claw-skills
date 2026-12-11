---
name: "tcm-constitution-recognition-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Photo appearance and lighting comparison | 照片外观与光照对照"
description: "Compare displayed colors in two manually selected regions of an authorized still photo | 对照授权照片中手动选定的目标区和光照参照区的显示颜色"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Photo appearance and lighting comparison | 照片外观与光照对照

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected file.

从安装目录使用 Python 3.11 或更高版本运行。读取所选文件前取得用户本次明确同意。

```sh
python3 -m scripts.tcm_constitution_recognition_analysis --input ./photo.jpg --consent --region 23,35,37,51 --reference 68,35,77,46
```

Install the bundled requirements. Choose JPEG, PNG or WebP. Select a target patch and a non-overlapping neutral reference patch under the same light. Coordinates are integer percentages from the visually oriented image, left,top,right,bottom.

安装包内依赖。选择 JPEG、PNG 或 WebP，在相同光照下选择目标区域和一个不重叠的中性参照区域。参照照片显示方向顺序填写左、上、右、下的整数百分比。

Read median RGB values and dark or bright pixel fractions for both patches. The difference is given in displayed RGB levels. A strongly colored or clipped reference is flagged for retaking the image. Camera processing and mixed lighting affect the values.

结果含两个区域的 RGB 中位数、暗部和亮部比例，以及显示 RGB 的差值。参照区偏色明显或暗部、亮部比例过高时会提示重拍。相机处理和混合光照会影响数值。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
