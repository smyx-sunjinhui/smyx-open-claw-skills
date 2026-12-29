# 生命涌现技能库 · Life Emergence Skills

按场景查找、安装和试用生命信号与图像观察技能。

- [中文技能目录与安装入口](https://lifeemergence.com/scene.html?lang=zh-CN)
- [English skill library and installation links](https://lifeemergence.com/en/scene.html)
- [全部技能源码 · Browse all skill packages](./skills)

## 按问题找样例 · Pick a question

[浏览 199 个中英文样例入口](./TRY.md) · [Browse all 199 web examples by task and file type](./TRY.md)

75 个表格或文本样例附有随包程序的实测输出。另 124 个媒体样例用于检查格式或参数。网页样例不需要账号，也不占云额度。

75 table and text examples include recorded local output. The other 124 examples check media formats or parameters. No account or cloud credits are needed for the examples.

- [20 粒种子中哪天有 16 粒发芽？](https://lifeemergence.com/skills/try/smyx-seed-germination-rate-prediction-analysis/?lang=zh-CN&src=github#trial) · [When did 16 out of 20 seeds sprout?](https://lifeemergence.com/en/skills/try/smyx-seed-germination-rate-prediction-analysis/?lang=en&src=github#trial)
- [哪 1.5 秒没有记录？](https://lifeemergence.com/skills/try/study-analysis/?lang=zh-CN&src=github#trial) · [Find the 1.5 seconds missing from a study log](https://lifeemergence.com/en/skills/try/study-analysis/?lang=en&src=github#trial)
- [分餐 A 吃了多少克？](https://lifeemergence.com/skills/try/smyx-picky-eater-detection-analysis/?lang=zh-CN&src=github#trial) · [How many grams of portion A were eaten?](https://lifeemergence.com/en/skills/try/smyx-picky-eater-detection-analysis/?lang=en&src=github#trial)
- [五季实收如何对照？](https://lifeemergence.com/skills/try/smyx-crop-yield-prediction-analysis/?lang=zh-CN&src=github#trial) · [Compare five harvests](https://lifeemergence.com/en/skills/try/smyx-crop-yield-prediction-analysis/?lang=en&src=github#trial)

下载单个 ZIP，解压后用 Python 3.11+ 在技能目录运行下列任一命令。先读代码和权限说明，再决定是否处理自己的文件。

Extract a single package and run one of these commands from its folder with Python 3.11+. Review the code and permissions before using personal files.

~~~sh
python3 -IB start.py --lang zh
python3 -IB start.py --lang en
~~~

## 快速开始 · Quick start

先选一个样例。有额度的开发者账号可以继续试用安装版。 Choose an example below. An activated developer account can then try the installed skill.

| 用途 | 中文入口 | English |
| --- | --- | --- |
| 免安装找出固定机位中的亮度变化 | [运行 8 秒样例](https://lifeemergence.com/skills/video-review/?lang=zh-CN&src=github) | [Run the 8-second sample](https://lifeemergence.com/en/skills/video-review/?src=github) |
| 复核守宫是否可见以及在洞口的位置 | [10 秒定格样例与人工参考](https://lifeemergence.com/skills/reptile-observation/?lang=zh-CN&src=github) | [Reptile clip and human reference](https://lifeemergence.com/en/skills/reptile-observation/?src=github) |
| 用一台待收手机的照片试跑外观质检 | [查看样例与门店试用](https://lifeemergence.com/skills/phone-inspection/?lang=zh-CN&src=github) | [Inspection sample and store pilot](https://lifeemergence.com/en/skills/phone-inspection/?src=github) |

以下命令用于安装本地视频技能。

```sh
npx skills add smyx-sunjinhui/smyx-open-claw-skills --skill local-video-activity-analysis
```

### 付费云复核 · Paid cloud review

标注 `signed-openapi-review` 的技能会先提取本机证据，再由生命涌现模型复核。使用已开通额度的 OpenAPI 账号，在命令环境设置 `SMYX_OPENAPI_ACCESS_KEY` 和 `SMYX_OPENAPI_SECRET_KEY`。每次确认后，成功复核扣 1 个分析额度。按各技能说明添加 `--confirm-paid-cloud`。[申请 OpenAPI 接入](https://lifeemergence.com/contact/?topic=developer)

Skills marked `signed-openapi-review` extract evidence on the device and use Life Emergence's hosted model for the review. Set `SMYX_OPENAPI_ACCESS_KEY` and `SMYX_OPENAPI_SECRET_KEY` for an activated account. Each approved, successful review uses one analysis credit. See the skill's instructions for `--confirm-paid-cloud`. [Request OpenAPI access](https://lifeemergence.com/en/contact/?topic=developer)

其他样例 · Other examples

[猫砂盆画面观察](https://lifeemergence.com/skills/litter-tray/?lang=zh-CN&src=github) · [Litter tray observation](https://lifeemergence.com/en/skills/litter-tray/?src=github)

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
