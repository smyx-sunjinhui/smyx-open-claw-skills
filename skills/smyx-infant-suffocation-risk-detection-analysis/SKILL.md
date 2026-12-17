---
name: smyx-infant-suffocation-risk-detection-analysis
version: 1.2.1
license: MIT-0
displayName: Care camera view comparison | 照护相机取景对照
description: Compare a selected camera region against an approved reference image to find dark or changed views
  | 对照经授权的基准图，复核指定相机区域变暗或画面变化
metadata:
  processing-mode: signed-openapi-review
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      bins:
      - python3
      env:
      - SMYX_OPENAPI_ACCESS_KEY
      - SMYX_OPENAPI_SECRET_KEY
    primaryEnv: SMYX_OPENAPI_SECRET_KEY
---
# Care camera view comparison | 照护相机取景对照

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Run with Python 3.11 or later from the installation directory after obtaining explicit approval to read the selected files.

从安装目录使用 Python 3.11 或更高版本运行。读取所选文件前，取得用户本次明确同意。

```sh
python3 -m scripts.smyx_infant_suffocation_risk_detection_analysis --input ./current.jpg --reference ./baseline.jpg --region 22,20,78,82 --consent --confirm-paid-cloud
```

Install the bundled requirements. Choose two authorized images with the same camera framing and resolution. Use JPEG, PNG or WebP. Give an integer percentage rectangle in visual orientation (left,top,right,bottom). Choose an unobstructed, evenly lit reference image.

安装包内依赖。选择同一机位、同一分辨率且已授权的 JPEG、PNG 或 WebP。按显示方向填写左、上、右、下的百分比。基准图应无遮挡且光照均匀。

The output measures dark and changed fractions and distinguishes unusable light from a changed scene. Camera shifts, household activity and shadows can also change the comparison. Review the original images to determine the reason. The command supports camera setup review.

结果显示暗部和画面变化比例，并区分光照不可比较和取景内容变化。镜头移动、活动或阴影也会导致差异，请回看原图查明原因。命令用于照护相机的取景检查。

[Privacy and local processing | 隐私与本机处理](PRIVACY.md)
