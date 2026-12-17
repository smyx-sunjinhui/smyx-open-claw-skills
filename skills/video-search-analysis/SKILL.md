---
name: video-search-analysis
version: 1.0.28
license: MIT-0
displayName: Clip Subject Search | 短视频主体检索
description: Locate sampled windows where a requested subject can be seen in a selected clip. | 在选定短片的抽样窗口中检索可见主体。
metadata:
  processing-mode: signed-openapi-review
  retention-policy: default-discard-one-month-max
  openclaw:
    requires:
      env:
      - SMYX_OPENAPI_ACCESS_KEY
      - SMYX_OPENAPI_SECRET_KEY
    primaryEnv: SMYX_OPENAPI_SECRET_KEY
---
# Clip Subject Search | 短视频主体检索

## 生命涌现付费云复核 | Paid cloud review

新版在本机提取证据，由生命涌现公司的模型生成复核结果。请使用已开通的生命涌现 OpenAPI 账号，在命令环境中配置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次成功生成复核结果扣减 1 个账号分析额度。开始前向用户说明这次会发送筛选后的测量值和状态，请用户确认云端处理及扣减，然后使用 `--confirm-paid-cloud`。`--consent`（适用时）仍用于授权本机访问文件。原始文件留在本机。输出保留原来的本机字段，并增加 `company_model_review`。服务端拒绝无额度账号。

This version extracts evidence locally. Life Emergence runs the paid model review on its own service. Configure `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated OpenAPI account. A successful review consumes one analysis credit. Explain that only selected measurements and statuses are sent, obtain explicit consent for cloud processing and the credit debit, then pass `--confirm-paid-cloud`. Where required, `--consent` continues to control local file access. Raw input remains on the device. Results retain their local fields and add `company_model_review`. The service rejects accounts with no available credits.


Locate sampled windows where a requested subject can be seen in a selected clip. 在选定短片的抽样窗口中检索可见主体。

## Local use | 本机使用

Install Python 3.11 or newer on macOS or Linux. Choose a file you have permission to use and explicitly approve the current run. / 在 macOS 或 Linux 上使用 Python 3.11 或更新版本，仅处理本次明确授权的本机素材。

The skill accepts local MP4, MOV, or AVI. / 支持本机 MP4、MOV、AVI。 The video path uses up to four samples near the start. / 视频最多使用片段开头的四个抽样帧。

Install Ollama and download the model before selecting your media. / 先安装 Ollama 并下载本机模型。

Use `--question animal`, `plant`, `person`, or `vehicle`. / 可以通过 `--question` 选择动物、植物、人物或交通工具。

```sh
python -m pip install -r requirements.txt
ollama pull qwen3-vl:2b-instruct
python -m scripts.video_search_analysis --input ./clip.mp4 --consent --question animal --confirm-paid-cloud
```

## Output | 输出

Read the JSON observation and review conditions. Review uncertain findings in the original file. Read the returned window offsets and review the original clip. The start is a nominal sampling offset. / 查看 JSON 中的观察和待复核项，必要时回看原始素材。根据返回的窗口起点回看原片，起点为抽样偏移。

[Privacy and local processing | 隐私和本机处理](PRIVACY.md)
