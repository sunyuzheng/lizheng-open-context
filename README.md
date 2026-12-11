# 立正 · Open Context

在几年前的一场访谈里，立正问了什么，嘉宾又是怎么答的？这个仓库把课代表立正（孙煜征）自 2020 年以来发表的文章、课程文字稿和音视频资料放在一起。你可以顺着一句话找到原视频的那一分钟，也可以把资料拿回去，做自己的搜索或问答工具。

**[直接用问问立正提问](https://ask.lizheng.ai/) · [按目录读原文](INDEX.md) · [用这份资料开发 Agent](docs/build-your-own-agent.md)**

## 从一个问题找回出处

| 想知道什么 | 从哪里开始 |
|---|---|
| 一期录坏的播客，立正怎么用 Claude Code 修回来的？ | 读[修音复盘](corpus/community-posts/20261208-podcast-audio-rescue-39147410.md)，里面有录音接错的原因、试过的方法和试听结果。 |
| 访谈里的一句话是谁说的？ | 从[对谈原文目录](index/dialogues.md)打开节目，按时间码找前后几句。节目简介用来找节目，判断是谁的观点要看对应的发言和说话人标记。 |
| 立正对数据科学家工作的建议，这几年有什么变化？ | 从[观点索引](catalog/claims.json)的 `ds-work` 找到[2020 年视频的 04:36](https://www.youtube.com/watch?v=11B89hfa-xY&t=276s)，再读[2026 年文章的第四条路](corpus/community-posts/20260412-career-transition-31595184.md)。前一段讲怎样看数据分析的价值，后一段讲留在公司做转型的人可以接手哪些工作。 |
| AI Builders 建议学多久？以前买的课程现在还能学什么？ | 查[现行课程事实](docs/current-facts.md)。每条事实标出适用对象和官网段落，约 40 小时指 AI Builders 核心课读教材加动手的总投入。要了解以前的版本，可以回看当时的公告。 |

资料既包括单口、对谈和 Shorts，也包括已获准收录的会员文字稿。原视频可能仍需会员才能观看。各类资料的数量、全文覆盖和使用许可随版本列在[资料目录](INDEX.md)。

## 数据结构

| 目录 | 内容 | 用途 |
|---|---|---|
| `corpus/` | 文章、课程与书籍文字、视频字幕、对谈原稿、原话摘录及译稿 | 阅读、检索与引用，保留作者、日期、时间码和质量 |
| `catalog/` | 人物、别名、节目、参与关系、伴读链接及来源目录 | 共享结构化事实，按人物和来源发现资料 |
| `context/` | AI整理的阅读地图、框架与判断卡 | 独立的提炼层，帮助阅读并回指原文 |
| `index/` | 按来源、时间与主题组织的目录 | 导航，由数据自动生成 |
| `scripts/` | 校验、导入、目录生成与本地搜索 | 维护和使用资料 |
| `docs/` | 数据合同、引用协议与开发说明 | 接入不同产品 |

`catalog/guests.json`分别保存实体、来源与参与关系，`catalog/guest-articles.json`保存已发表伴读文章的链接，`catalog/guest-names.json`是由它们生成的名字表。人物ID稳定，姓名、别名、介绍和链接可持续校准。结构化对谈原稿保留字幕单元及各自的时间码、发言者和质量。

立正作为嘉宾参加其他节目的记录另存于[`catalog/guest-appearances.jsonl`](catalog/guest-appearances.jsonl)，区分主持人、录制版、剪辑版及各自时间轴。已收录文字稿的版本回指`corpus/dialogues/`并保留字幕质量状态，尚无可靠原稿的节目保留目录状态。可从[做客节目阅读地图](context/guest-appearance-reading-map.md)入手，也可以看立正做客乌素《提钱退休》的[回放伴读](corpus/community-posts/20261207-wusu-lizheng-intensity-39123199.md)。

同一期节目有多个入口时，[作品目录](catalog/works.json)用 `work_id` 关联正片、录制版、播客、切片和伴读。比如 Orca 访谈里聊到怎么管理四百多个任务的那段话，剪辑版在 [25:46](https://www.youtube.com/watch?v=LZlbXApG60E&t=1546s)，录制版在 [41:46](https://www.youtube.com/watch?v=YpaX8qJJwGc&t=2506s)。引用时请用所读版本的时间码。

每版收录的文件及其校验值由[`release-manifest.json`](release-manifest.json)固定。

短视频也在资料库中，见[Shorts 目录](index/short-videos.md)。盘点单独读取频道的 Shorts 栏目，区分已有文字、待补字幕与质量暂缓；访谈切片保留嘉宾归属，有明确长片关联时记录来源关系，但时间点仍定位到短片。字幕收录、逐字听校和说话人确认是三个不同状态。

## 使用

下载仓库后，在根目录用 Python 3 就能检索。比如想找录音修复的原文，可以运行

```sh
python3 scripts/search.py "一期录坏的播客" --layer raw --json
python3 scripts/search.py "职业发展" --layer derived --json
python3 scripts/search.py "growth accounting" --type book
python3 scripts/search.py "项目复盘" --type video
python3 scripts/search.py "科学能解释的东西很少" --type excerpt
```

结果带原文片段、来源、日期和归属，视频可定位到对应时间点。原稿与AI提炼分别检索；节目参与者用于发现资料，字幕单元用于确认具体发言。

接入Agent或其他产品：

1. [资料架构](docs/conversation-architecture.md)：数据、提炼与Context Infra的分工。
2. [来源模型](docs/source-model.md)：身份、作者、时间、版本、归属和质量字段。
3. [对谈格式](docs/dialogue-ingestion.md)：结构化字幕与导入流程。
4. [回答协议](docs/answering-contract.md)：引用、综合与推断的呈现。
5. [开发指南](docs/build-your-own-agent.md)：检索和推荐的参考流程。

## 维护

资料修改在本仓库完成，校验后生成release。网站从固定commit和manifest生成嘉宾页快照；Context Infra重建语料副本、索引与证据包。更新数据与调整检索策略各在其所属项目进行。

```sh
python3 scripts/validate_release.py --write-manifest
python3 scripts/validate_release.py
```

原稿、精校版本和质量依据保留可追溯关系。公开release按已审阅的源文件及许可收录，具体规则在`config/`。新素材在本地整理后，审阅准确公开变更，再发布到main。每次收录了哪些资料，可查[更新记录](CHANGELOG.md)。发现错字、归属问题或断链可[开issue](https://github.com/sunyuzheng/lizheng-open-context/issues)。

## 许可

每份资料保留自己的许可：

- 立正的自有文字与AI整理：CC BY 4.0。
- 已授权的课程、会员与对谈文字，以及书和博客中文版：立正参考使用许可，支持阅读、搜索、免费问答与短引用。
- 他人的作品和嘉宾发言：原作者保留权利。
- 目录数据：CC0 1.0。
- 程序和说明：MIT。

具体使用条件见[LICENSE.md](LICENSE.md)。`--license open`可限定搜索自由再利用的资料。

## 使用与交流

实际产品：[个人网站](https://www.lizheng.ai/guests) · [问问立正](https://ask.lizheng.ai)

参考实现：[真本事Advisor](https://github.com/sunyuzheng/zhenbenshi-advisor) · [Superlinear Advisor](https://github.com/wyuebei-cloud/superlinear-advisor) · [社区项目](COMMUNITY-PROJECTS.md)

欢迎带着使用结果、问题或新的实现加入[仓库讨论](https://www.superlinear.academy/c/tools/lizheng-context?utm_source=github&utm_medium=referral&utm_campaign=lizheng_open_context)。
