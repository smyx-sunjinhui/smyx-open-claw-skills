# 生命涌现技能库 · Life Emergence Skills

按场景查找、安装和试用生命信号与图像观察技能。

- [中文技能目录与安装入口](https://lifeemergence.com/scene.html?lang=zh-CN)
- [English skill library and installation links](https://lifeemergence.com/en/scene.html)
- [全部技能源码 · Browse all skill packages](./skills)

## 快速开始 · Quick start

[免安装运行 8 秒样例](https://lifeemergence.com/skills/video-review/?lang=zh-CN&src=github#example) · [Run the 8-second sample in your browser](https://lifeemergence.com/en/skills/video-review/?src=github#example)

从本地视频样例开始。安装后，打开样例页下载测试视频，按步骤运行并核对输出中的画面变化时间。
Start with the local video example. After installation, download the sample clip, follow the run instructions, and check the timestamps for visible changes.

```sh
npx skills add smyx-sunjinhui/smyx-open-claw-skills --skill local-video-activity-analysis
```

[中文运行步骤与测试视频](https://lifeemergence.com/skills/video-review/?lang=zh-CN&src=github) · [English instructions and sample clip](https://lifeemergence.com/en/skills/video-review/?src=github)

将命令中的技能名换成 `phone-appearance-inspection` 或 `smyx-litter-box-usage-monitor-analysis`，即可安装下方两个样例对应的技能。
To install either of the other example skills, replace the skill name with `phone-appearance-inspection` or `smyx-litter-box-usage-monitor-analysis`.

### 付费云复核 · Paid cloud review

标注 `signed-openapi-review` 的技能会先提取本机证据，再由生命涌现模型复核。使用已开通额度的 OpenAPI 账号，在命令环境设置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次确认后，成功复核扣 1 个分析额度。按各技能说明添加 `--confirm-paid-cloud`。[申请 OpenAPI 接入](https://lifeemergence.com/contact/?topic=developer)

Skills marked `signed-openapi-review` extract evidence on the device and use Life Emergence's hosted model for the review. Set `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated account. Each approved, successful review uses one analysis credit. See the skill's instructions for `--confirm-paid-cloud`. [Request OpenAPI access](https://lifeemergence.com/en/contact/?topic=developer)

## 可直接复现的样例 · Reproducible examples

| 用途 | 中文样例 | English example |
| --- | --- | --- |
| 标记固定机位的画面变化 | [本地视频画面变化](https://lifeemergence.com/skills/video-review/?lang=zh-CN&src=github) | [Local video activity](https://lifeemergence.com/en/skills/video-review/?src=github) |
| 复核收机照片中的外观缺陷 | [二手手机外观质检](https://lifeemergence.com/skills/phone-inspection/?lang=zh-CN&src=github) | [Used-phone inspection](https://lifeemergence.com/en/skills/phone-inspection/?src=github) |
| 观察指定画面范围内是否有猫 | [猫砂盆画面观察](https://lifeemergence.com/skills/litter-tray/?lang=zh-CN&src=github) | [Litter tray observation](https://lifeemergence.com/en/skills/litter-tray/?src=github) |

样例页提供输入文件、预期输出、安装依赖及运行方式。每个 Skill 的 `SKILL.md` 也记录了其适用条件。使用自己的素材前请确认授权。

Each example includes an input, expected output, dependencies and run instructions. See each package's `SKILL.md` for scope and prerequisites.

在 [Discussions](https://github.com/smyx-sunjinhui/smyx-open-claw-skills/discussions) 反馈复现结果时，欢迎附上运行环境和使用的样本类型。

## 宠物观察 · Pet observation

**爬宠晒点与躲避观察 · Reptile basking and hiding.** 准备 Python 3.11+、Ollama 和一段你同意本次处理的本地视频。技能从开头抽样最多四帧，输出可复核的移动、躲避或停留线索。 Use a short local clip you have approved for processing. The skill samples up to four frames for visible movement, shelter use or resting. [运行步骤和模型要求 · Setup and model requirements](./skills/smyx-reptile-thermoregulation-behavior-analysis/SKILL.md)

```sh
npx skills add smyx-sunjinhui/smyx-open-claw-skills --skill smyx-reptile-thermoregulation-behavior-analysis
```

**宠物跑步机记录 · Measured treadmill log.** 在已安装的技能目录，把下面的合成记录保存为 `record.csv`。预期覆盖 10 秒，估算皮带移动 10 米，记录的脉搏样本为 0。 Save the synthetic data below as `record.csv` in the installed skill folder. Expected results are 10 seconds covered, 10 metres of estimated belt travel, and zero pulse samples. [技能包与输入说明 · Skill package and input format](./skills/smyx-pet-treadmill-intensity-analysis/SKILL.md)

```csv
elapsed_s,speed_m_s,heart_bpm
0,1.0,
5,1.0,
10,1.0,
```

```sh
python3 -m scripts.smyx_pet_treadmill_intensity_analysis --input ./record.csv --consent --max-gap-s 15
```

## 六个专题 · Six topics

- [健康守护](https://lifeemergence.com/skills/topics/care/?lang=zh-CN) · [Health and care](https://lifeemergence.com/en/skills/topics/care/)
- [儿童成长](https://lifeemergence.com/skills/topics/child-development/?lang=zh-CN) · [Child development](https://lifeemergence.com/en/skills/topics/child-development/)
- [宠物健康](https://lifeemergence.com/skills/topics/animals/?lang=zh-CN) · [Animal observation](https://lifeemergence.com/en/skills/topics/animals/)
- [植物健康](https://lifeemergence.com/skills/topics/plants/?lang=zh-CN) · [Plant observation](https://lifeemergence.com/en/skills/topics/plants/)
- [安全与行为应用](https://lifeemergence.com/skills/topics/safety-and-activity/?lang=zh-CN) · [Safety and activity](https://lifeemergence.com/en/skills/topics/safety-and-activity/)
- [应用工具](https://lifeemergence.com/skills/topics/practical-tools/?lang=zh-CN) · [Practical tools](https://lifeemergence.com/en/skills/topics/practical-tools/)
