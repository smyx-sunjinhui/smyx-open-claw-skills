---
name: "smyx-chinese-herbal-ingredient-trend-analysis"
version: "1.2.0"
license: "MIT-0"
displayName: "Plant Material Appearance Tracking | 植物原料外观时序对照"
description: "Compare time-stamped CIELAB readings from the same prepared batch and report lightness and color differences. | 对同一批原料按时间比较色度计测得的明度和颜色变化。"
metadata:
  processing-mode: local-file
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins: [python3]
---

# Plant Material Appearance Tracking | 植物原料外观时序对照

Compare time-stamped CIELAB readings from the same prepared batch and report lightness and color differences.

对同一批原料按时间比较色度计测得的明度和颜色变化。

Run with Python 3.11 or later from the installation directory. Ask for explicit approval before reading the selected CSV file.

从安装目录使用 Python 3.11 或更高版本运行。取得用户本次明确同意后再读取所选 CSV 文件。

```sh
python3 -m scripts.smyx_chinese_herbal_ingredient_trend_analysis --input ./record.csv --consent
```

Input uses the CSV columns `elapsed_h,l_star,a_star,b_star` in this order.

CSV 表头按顺序填写 `elapsed_h,l_star,a_star,b_star`。

用同一照明条件及测量设置记录 CIELAB 三个坐标。按先后顺序保留基线，输出各时点相对基线的 CIE76 色差。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
