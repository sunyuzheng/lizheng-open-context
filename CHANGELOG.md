# 更新记录

## 2026-12-20 两位嘉宾的简介

[毕树超](https://www.lizheng.ai/guests/shuchao-bi)和[田渊栋](https://www.lizheng.ai/guests/tian-yuandong)的目录简介换成现在的身份：毕树超在 Meta 超级智能实验室，此前联合创办 YouTube Shorts、在 OpenAI 负责多模态后训练；田渊栋是 Recursive Superintelligence 联合创始人，此前是 Meta FAIR 研究总监。节目里当时怎样介绍他们，仍按节目和年份原样保留。

## 2026-12-19 社区回放、文章和视频

[梁津晶演示 Orca 的直播](https://www.superlinear.academy/c/recording/orca-jinjing-live-20261218)里，她讲了 9 月的 400 个任务怎么算、12 月为什么降到 100 个，以及接下来想把什么交给 bot。[带说话人的文字稿节选](corpus/dialogues/dialogue-circle-39507587.json)沿用社区原片时间。看 [YouTube 版](https://www.youtube.com/watch?v=cNn7L4-tmKs)时，两个版本的进度条略有差异。

本次收录七篇社区文字，含两篇公开回放伴读和三篇会员空间的作者文字节选。[屠龙大师课](https://www.superlinear.academy/c/recording/yang-ying-masterclass-highlights)保留公开案例与会员回放入口。另有鸭哥的 AI Builders 2027 文章，目录给出署名和原文链接。

视频新增三条长片、九条带发布者字幕的 [Shorts](index/short-videos.md) 和上面的直播。[AI Builders 2027 视频](https://www.youtube.com/watch?v=vsDo2MUE6Aw)有五处口播与画面或发布说明不符，文字稿在原位置标明省略。当前课程安排请查[课程官网](https://ai-builders.com/curriculum)。

## 2026-12-11 社区新文、访谈和课程页

新增八篇社区文字，其中两篇来自已授权的会员空间，五篇以节选收录。可以从[播客修音复盘](corpus/community-posts/20261208-podcast-audio-rescue-39147410.md)、[广告与 AI 助手](corpus/community-posts/20261209-chatgpt-ads-banner-39200502.md)和[通用具身智能](corpus/community-posts/20261211-embodied-ai-under-one-percent-39271709.md)读起。乌素主持的《提钱退休》进入做客目录，导读回指[社区回放](https://www.superlinear.academy/c/recording/wusu-lizheng-intensity)和[小宇宙节目主页](https://www.xiaoyuzhoufm.com/podcast/6415b15cad5adecf3188c96f)。

视频目录补入 19 条已发布记录，其中 15 条是 Shorts。12 条短视频收录带时间码的中文字幕，7 条来自发布者字幕，5 条来自与发布剪辑已配对的本地机转字幕。每条的字幕状态和原片关联见[短视频目录](index/short-videos.md)。

[AI Builders 课程首页快照](corpus/course-pages/ai-builders-2027.md)同步人民币信用卡支付与公司报销的说明。

## 2026-12-05 只说「社区」时也认得出是免费社区

立正 12-05 看过问问立正那边量的结果后说「推」。

免费社区这条现状事实（`free-community-entry`，在 `config/current-fact-routes.json`）补了 15 个提问里会用到的叫法：你的社区、你们社区、这个社区、立正的社群、超线性的社区、superlinear 社区、Superlinear Academy 社区、Superlinear AI 等。另外加了 `standalone_names`：「社区」「社群」两个词只在单独出现时算它，怎么判断单独出现由问问立正那边定。这两个词不放进 `aliases`，因为 `aliases` 里的词出现在哪儿都算，「开源社区」「付费社区」也会被当成这里。「超线性学院」「Academy」仍然指整个学院和课程。

## 2026-12-04 文字稿里讲当时怎么加入、多少钱的话换成标记

核对「社区有没有门槛」这类问题时，问问立正的回答把2025年一期播客里的「门槛就是回一个帖」当成了现在的办法。社区现在免费进。这类话留在文字稿里，会一直拿过去的安排回答现在的问题。

这次把9期节目里的13处换成了标记，2期的英文译稿跟着换了3处。标记写明讲的是哪年哪月的事、现在该看哪一页。比如[社区上线那期](corpus/videos/20240811-qazg9OZDp6o.md)的00:05:01，原来是加入方法和按月收费的门槛，现在是一行“[这里讲的是2024年8月加入社区的办法，现在已经不同，已省略；现在怎么加入以超线性学院会员页为准]”。

- 加入社区的办法（门槛、邀请码、限时免费、买课才能进），9处：[社区上线那期](corpus/videos/20240811-qazg9OZDp6o.md)2处、[竹子天花板](corpus/dialogues/youtube-omAUYRo3Fvc.json)1处、[小火车商业进化论](corpus/dialogues/dialogue-xiaoyuzhou-691a7452d9014ae7a20f20d2.json)3处、[牛油果烤面包](corpus/dialogues/dialogue-xiaoyuzhou-69af96999e77d8f89f26350d.json)1处、[“精英阶层”正在如何重构教育](corpus/dialogues/youtube-UU-VfbWbvV0.json)1处、[《明知道这里会越来越坏，为什么我们还是不走？》](corpus/videos/20260702-3RgQdcQWOJc.md)1处。
- 课程价格和优惠，3处：[2024年12月](corpus/videos/20241217-OHrVsgsaq9o.md)说的涨价和折扣码1处；[2026年7月](corpus/videos/20260718-OVDAZUGr8RI.md)2处，一处预告涨价和随课送的社区时长，一处说现在买是涨价前。两处中间讲为什么这样定价的一句留着。
- 会员微信群，1处：[2024年5月](corpus/videos/20240512-_Z-hHbGI3pg.md)。

没有动的：讲为什么设门槛的话、带着日期的回忆、别人讲自己经历的话；只是名字或地址旧了、今天仍然对的说法，比如旧地址现在仍会跳到社区；只带折扣码的句子，等确认码还能不能用再定。原视频和原节目没有改。

清单在`config/outdated-statements-policy.json`，每条记了节目、起止时间、条数、那几句话的指纹和依据。被换掉的话不留在这一版里，仓库的历史版本里仍查得到。4个访谈文件的文字变了，绑定它们的哈希、条数和发言者标注一起更新，原来的值记在清单里。做法见[来源模型](docs/source-model.md)。

## 2026-12-04 把23篇社区帖子换成原帖现在的正文

把这里存的286篇帖子和原帖现在的页面比了一遍。184篇有公开页面，其中23篇的正文落后于原帖，这次换成现在的版本；标题、链接和所在空间都没变。

- [《Superlinear Academy 101｜产品、权益与社区地图》](corpus/community-posts/20260425-101-32005619.md)：原来存的是8月30日的版本，写着四门课、“两年半，13期”。现在是三门课、“三年、14期”，社区地图按左侧栏的分组重排。
- 6篇里讲当时情况的句子已经从原帖删掉，这里跟着删：限时开放注册、“社区虽然有门槛”、已经截止的促销价、旧折扣码、已经结束的报名链接和候补名单说明。见[《从焦虑AI到驾驭AI，需要环境与行动的滋养》](corpus/community-posts/20260125-superlinear-ai-28982640.md)、[《社群规则（2024.8.6版本）》](corpus/community-posts/20240806-2024-8-6-13759719.md)、[《真本事》新书上市](corpus/community-posts/20251103-book-26549642.md)、[Growth Data Analytics Playbook两章预览](corpus/community-posts/20251117-growth-book-27004351.md)、[访谈田渊栋博士的总结](corpus/community-posts/20251025-2025-10-24-ai-26305018.md)、[《AI课程介绍｜如何学习？》](corpus/community-posts/20241022-ai-9f974f-15783200.md)。
- 4篇旧公告的最上面多了一句“注（2026年12月）”，说明文中的价格、权益和日期后来有调整，以课程页和会员页为准：[Build with AI第十二期报名截止](corpus/community-posts/20260409-ai-build-with-ai-4-31509163.md)、[Launching a new module -- Agentic AI](corpus/community-posts/20241219-launching-a-new-module-agentic-ai-17177994.md)、[《我们要做一个年费会员社区，叫 Stay Superlinear》](corpus/community-posts/20260713-stay-superlinear-34456888.md)、[7月25日的社区更新](corpus/community-posts/20260725-stay-soft-open-34824757.md)。
- 5个板块的置顶说明在11月改短过，换成现在的写法：自我介绍、Knowledge Bank、Share Your Projects、活动回放、工具箱。
- 另外7篇是作者后来改的几处字句，或者原帖里引用的课程、课目改了名字，比如“选修 · Agentic AI · 原理实践”现在叫“老版 · Agentic AI · 已停更”。

没有比的：101篇会员空间的帖子没有公开页面，这次只换了上面列出的1篇。另有9篇只差链接写法和标点，没有动。目录里这23篇的更新日期改成原帖的修改日期，别的字段没有变。

## 2026-12-03 至 04 日 节目简介帮助定位对谈

嘉宾目录里有介绍的节目从 15 期增至 295 期。简介保留本期的话题、嘉宾和章节，剔除频道通用推广及过期报名。平台原文和根据节目档案整理的介绍分别记录来源。问问立正用简介检索节目，再回到字幕确认发言人和原话。[节目说明的来源约定](docs/source-model.md)

## 2026-12-02 同步社区文章、节目与课程页面

社区新增33篇立正账号发表的文字（31篇公开空间、2篇会员空间）。[帖子目录](index/community-posts.md)标出17篇节选，保留作者原文和对应的原帖入口。回放页的伴读按整理稿检索。[做客目录](catalog/guest-appearances.jsonl)补入《小火车商业进化论》和《离钱近一点》的本次回放。中文 Knowledge Bank 另补了3篇其他作者文章的署名和原帖链接。

[频道目录](index/videos.md)新增52条，其中24条是Shorts。9支单口、2场访谈和24条Shorts收录了带时间码的发布者字幕。另17条保留节目链接和访问状态，包括5条会员视频。

郑昌熙访谈《李飞飞收购郑昌熙：有生之年，我们可能看不到通用机器人出现》的原视频现需 YouTube 频道会员观看，11 月 1 日获准收录的[历史字幕](corpus/dialogues/youtube-y6kRa1vGAwA.json)仍可公开阅读。

[AI Builders课程页](corpus/course-pages/ai-builders-2027.md)更新了国内跟课工具、订阅预算与部署保留期。官网现在写明，Builder Space 应用从首次部署之日起至少保留一年。[Stay会员页](corpus/course-pages/stay-superlinear-membership.md)同步了最新服务说明。

## 2026-11-18 收入课程站和会员站页面，作为现行课程事实的原文

有人在问问立正里问「立正的AI课到底教什么的，跟市面上的课有什么区别？」，回答没用上前一天写的课程地图。原因是：问问立正答问题只引用原文，AI整理的课程地图只用来帮人找原文；而「现在有哪几门课、各学什么、多少钱」在素材库里没有一篇原文，回答只能用旧帖和旧采访（11-10有一条公开回答还说是四门课、含Agentic AI）。立正当天定：课程站上的文字算他发表的原文，学员评价等别人的话不算。

新收3页，放在 `corpus/course-pages/`，目录见[课程站与会员站页面](index/course-pages.md)：课程站首页（三门课、怎么学、价格、两位老师、常见问题）、课程细节页（每门课练什么、全部课目）、年费会员页。和立正的其他文字一样按 CC BY 4.0 使用，署名立正和鸭哥。学员评价、学员故事、会员问答案例、推荐语、鸭哥教材节选和视频不收；联系邮箱改成「见原页面」；页面打开时才算出的「下一场」标签不收（静态页面里那一行会过时）。每页写明快照日期；`config/course-pages-policy.json` 记下取哪几块、去掉哪些，并按哈希钉住文字。课程站每次上线后用 `scripts/import_course_pages.py --fetch --write-policy` 重新导入、看过改动再发布。

课程地图（`context/superlinear-courses-map.md`）仍只做导航，开头加了一句指向这3页原文。判断卡没有改。

## 2026-11-14 两期做客节目的英文标题改成正式版的标题

听懂涨声（10-29）和灵感爆棚（10-21）两条做客记录早先登记的是直播录制版，英文标题写着 “(live recording)”；链接和中文标题后来都换成了正式上线的那一期，英文标题没跟着改。现在按正式版的中文标题重写。只动 `catalog/guest-appearances.jsonl` 里这两条的 `title_en`。

## 2026-11-12 补入公开短视频

单独盘点频道 Shorts 栏目的131条记录：新增91份带时间码原稿、3,251个字幕单元；保留7份已有结构化原稿和1份既有会员字幕，合计99条已有文字。另28条尚缺可核对的字幕、4条因文本串错、不可读、无有效语音或异常时码暂缓，均保留原视频链接及原因，见[短视频目录](index/short-videos.md)。本次不改会员视频的访问权限，不收未来排期或已撤回视频。

新原稿中69条完成文字上下文归属核对：2,668个单元归于立正，58个单元归于Marco Casalaina；评论引文与AI答案演示分别标为转述，其他拿不准的发言保持未知。Marco的四条切片关联已公开长访谈，仍使用各自短片时间轴。字幕复制不声称重新逐字听校；本地归档与平台字幕分别标明来源和未核实质量。

新增默认仅预览的Shorts导入器，绑定实际公开状态、栏目记录、字幕hash与本地来源复核；目录由统一发布命令生成，后续可继续补入缺失字幕。

## 2026-11-10 刘润读书会：假工作的终结

收录11月2日做客刘润读书会的[公开回放伴读](corpus/community-posts/20261109-liurun-end-of-fake-work-20261102-38234972.md)和[03:37:39完整对谈字幕](corpus/dialogues/dialogue-circle-38234972.json)。伴读采用线上最新已发表版本，保留AI整理身份；完整字幕保留5,681条原始文字与社区版时间码、四处明确听不清标记及既有校对状态。

节目由玄子主持，立正做客，不把刘润列为发言者。208条发言单元经本次文字归属核对，其余保持待核；未声称完整人工听校。正文与原稿共享来源关系，保留课件和原帖链接，第三方发言保留原权利。

## 2026-11-10 新嘉宾的简介尽量自动补，补不上也不拦发布

新嘉宾进目录时简介是空的，9、10月的六位新嘉宾页面因此空了一个多月。立正的要求：新嘉宾尽量自动有简介，没有的话发布优先。

- 发布校验（`validate_release.py --write-manifest`）现在先读节目的公开简介：明写了嘉宾身份的（`嘉宾：姓名，身份`等三种写法），自动填成这位嘉宾的目录简介，已有的不改。
- 简介里只有成段叙述的不猜。新脚本`scripts/guest_profiles.py`列出还没有简介的嘉宾和可用的依据（节目简介里提到他的句子、字幕开场的介绍），供收录时补写。
- 缺简介不算错误，只在发布校验和对账报告里列出来。
- 用这套办法回头核对了近期节目：Gene Tabach的简介按节目简介里“嘉宾背景与近况”更新（现在OpenAI的B2B团队；录制时任Grow Therapy数据负责人，字幕把公司名听成了Growth Therapy）。

同一天立正定了：有嘉宾的节目，视频简介固定带一行`嘉宾：姓名，身份`。配套两处改动：收录字幕时（`ingest_published_captions.py --write`）顺手把视频简介存进这期节目的`description`；只写了`嘉宾：姓名`的那一行不再把后面一行误读成身份。

做法见[对谈资料](docs/dialogue-ingestion.md)的“新嘉宾的简介”。

## 2026-11-10 嘉宾介绍逐条核对

网站的嘉宾页开头用的是每位嘉宾最新一条节目里的介绍。把原有的154条对着字幕逐条核了一遍，又给没有介绍的嘉宾找了一遍：

- 6条张冠李戴，删掉：俞舟2025年9月那条是现场观众在介绍自己；Kelly Xu、边璐、小露、高寒和朱一丰2023年8月那条，原话其实是主持人在讲自己的经历。
- 3条和原话对不上，改写：朱少军那条把“所在的创业公司”写成了“创办”；刘嘉那条写的“清华大学教授”不在引的原话里，换成他讲2020年到清华的那一段；四位亚马逊经理的组合页原来只写了其中一位。
- 15条说的不是身份（“在Meta已工作10年”“UC Berkeley出身”这一类）：同一期里有介绍身份的句子就换过去，没有就删掉，由目录简介来顶。
- 5条把语音识别的错字带进了介绍（The Data Scientist Show、耶拿大学、璞意、得觉、腾讯PCG副总监），改正。
- 26位原来没有介绍的嘉宾补上了，2026年9、10月的新嘉宾都在内。
- 76位嘉宾的目录简介（`guest_company`、`guest_title`）改了：新嘉宾补齐；空着或已经过时的，按节目里的说法和节目简介改写，说不准现职的写“前……”；公司和头衔里重复的词去掉。节目里没有说出雇主的嘉宾，简介也不写雇主。

现在130位嘉宾共169条介绍。

按“发布字幕”导入的5期节目，字幕单元只编`cue-N`。介绍的出处仍然写全（`youtube-…#cue-N`），校验现在按这个写法也能找到它们。

## 2026-10-29 近期做客访谈

补入《听懂涨声》《灵感爆棚》《中国好生意》《不止牛马》《上桌》和沈明高博士对谈六场近期做客的原稿与[独立阅读导航](context/recent-guest-appearances-20261029.md)。保留主持人、立正与待核发言的区别，只将明确核对的陈述作为本人观点依据。既有原稿不覆盖。

《听懂涨声》和《灵感爆棚》的正式播客版与原目录里的YouTube录制版分别保留时间轴；《中国好生意》同时登记正式音频与已收录的社区录像，字幕对应后者。《不止牛马》《上桌》使用已经公开的社区版本，录前准备和录后安排不从未删减制作源补回。各版本保留第三方权利、公开状态与字幕质量，《上桌》仍明确是AI校后候选，不声称完整人工听校。

沈明高博士对谈以10月27日的实际公开发表状态为准，未沿用本地旧的草稿说明。“四成”使用体感归沈明高，立正之后关于九成或九成五的判断保留具体语境，不写成实测结果或效果保证。

新增发言归属和精确文件hash绑定本次2026-10-29收录请求；兼容既有授权记录。生成的对谈索引按所有版本读取参与者，避免仅绑定在`source_versions`的原稿丢失姓名。

## 2026-10-11 297期对谈按声纹标出说话人

297期公开对谈按声纹比对标出说话人：立正49,271句、嘉宾100,889句，拿不准的句子保持待核；嘉宾只在节目恰好列了一位、且只找到一个其他声音时标名字。每句另有言语行为，立正的提问、介绍、回应、玩笑和转述不算他的观点。检验：人工核对过的47句里，立正的15句全部认出，嘉宾的话没有一句被标成立正；29句嘉宾自我介绍、18句对立正说话的句子和8期立正没出声的节目里也没有。声音和目录记录对不上、或认不出立正的38期对谈先不标，等立正听过样本确认。

## 2026-10-11 节目里的嘉宾介绍

113位嘉宾有了出自节目的介绍（`introductions`，共154条）：每条写明是哪期节目、在字幕的哪几句、几秒开始，并保存原话；原话必须与公开字幕逐字一致，由校验核对。介绍由AI按原话撰写，只用原话说出的事实，反映节目当时的身份。没有节目介绍的嘉宾，网站把目录里的职位与公司作为“简介”显示，不再称为节目中的介绍。

## 2026-10-11 对谈的说话人归属与切分

对谈单元可以由声纹比对确定说话人（`audio-voice-match`），方法、阈值、检验结果和每期的hash记录在`config/audio-speaker-policy.json`，绑定在对谈收录清单里；原文或标注改动而没有重做比对时校验失败。`scripts/voice_attribution.py`在本机完成嵌入、标注、言语行为和写入，立正的声纹特征不进入仓库。对谈切成两种片段：完整字幕片段按时间切分、不归给任何人；说话人片段按说话人和言语行为汇集，只有陈述能代表说话人的观点。对谈片段和视频字幕片段每行只写时间，链接由片段地址和秒数生成。

## 2026-10-11 组合与成员

7个多人组合写明了成员（`members`），成员自己有人物页时直接关联：组合的节目自动列入成员页，名字表里成员名指向本人，「Mandy」不再同时指向本人和「Leo & Mandy」两条记录。组合名字里列出的人必须都是声明过的成员，校验检查两边一致。

## 2026-10-11 重复事实自动生成

视频目录里的嘉宾名字、嘉宾节目标题和对谈原稿位置改由人物目录与对谈授权清单自动推出：65期过期或缺失的嘉宾名字、4个旧标题随之更正，331期有结构化原稿的节目不再被记为只有目录。参与关系按节目日期编号。新增名字表`catalog/guest-names.json`，收录括号前的本名、括号里的称呼、组合成员与主持人名字，网站和问问立正按同一张表找人。目录条目在检索中标为Structured层，不再算作原文；有嘉宾的视频改按人物目录做权利检查。

## 2026-10-11 发表来源与资料维护

明确已发表原文与媒体是主要事实依据，Open Context统一维护可回源的文本和结构化记录。架构区分采集、资料校准、提炼与调用，在线产品使用固定快照。README的动态资料数量统一指向数据生成的目录与manifest，移除发布脚本对README重复计数的要求。

## 2026-10-11 资料版本与消费者验收

资料架构明确消费者的固定版本合同：网站目录快照与版本记录一起生成并在构建时校验；问答语料先完成候选校验再替换。最终验收按各处实际部署的release核对来源、目录和索引。

**Changelog** · 每次发布的准确数量、来源快照日期与文件哈希见 [`release-manifest.json`](release-manifest.json)。

## 2026-10-11 本人材料与对谈索引

人物目录按明确来源维护参与关系，补齐个人与多人组合的记录及同名检索入口。视频导出直接读取这份共享目录，并保留已授权的对谈快照。249份单人主讲文字稿与对谈分开列出；旧视频表的发言归属与结构化原稿统一，一份误列为单人主讲的AI译稿退出公开译稿目录。原句和时间码保留。问问立正按用途组织材料：普通回答使用立正的直接来源，找资料检索全库；发言归属检查覆盖正文、推荐理由及后续问题。

## 2026-10-11 对谈原稿与统一嘉宾目录

新增339份结构化公开对谈原稿、248,599条字幕单元，保留原文字、时间码、来源版本与发言归属。原稿可直接检索；摘要、阅读地图与判断卡作为独立提炼层回指原文。文字经过AI校对和改动复核，具体质量与待核数量保存在每份原稿中。

嘉宾资料并入`catalog/guests.json`：人物和别名、节目、参与关系、稳定ID与旧页面链接统一维护。`catalog/guest-articles.json`关联23篇已发表的伴读文章。网站从固定release生成嘉宾页，问问立正从同一release构建检索；来源字段贯穿回答、历史与分享。目录合并后，同一个节目的标题、日期和链接由一条记录提供。

现有218份会员字幕授权快照、6份指定公开对话及132段本人发言摘录继续保留。结构化公开对谈按`config/public-dialogue-policy.json`的精确ID与hash收录。原文、提炼和目录的职责见[资料架构](docs/conversation-architecture.md)。

## 2026-10-07 视频资料更新

新增《AI时代，为什么必须要做“个人网站”？》的公开原文；更新《如何炒作一个AI概念？以Jev为例…》的字幕。问问立正已同步该版本。

## 2026-10-04 塑造价值观的对话：问道、赵智沉、王路、Leon

**为什么做。** 立正说，问道（格桑泽仁）和他跟王路、赵智沉、Leon 的对话，是他价值观塑造的重要组成部分，要求把它们找出来认真分析，整理成底层素材并提炼用好。

**十二场对话的字幕。** 其中六场是会员视频，字幕原本就在仓库里：问道、赵智沉两场、Leon 的《如何赚第一桶金，和超越中产阶级》和与露露谈教育两期。这次按同样的条件补入六场公开对话的字幕全文：2021 年的《Influence Without Authority》《打工人如何获得财富自由？》，2023 年 Multiple-Fire 系列三期，以及 2026 年和王路聊《金刚经》。都在 [`corpus/videos/`](corpus/videos/)，按[立正参考使用许可](LICENSES/LicenseRef-Lizheng-Reference-Use-1.0.md)开放，嘉宾的话归嘉宾本人。精确范围和字幕哈希见 [`config/values-conversations-policy.json`](config/values-conversations-policy.json)，导入脚本是 `scripts/import_values_conversations.py`。视频目录里的「@charisma-Leo」系列是另一位嘉宾，不在其中。

**他本人说的话。** 字幕不标说话人，整篇不能当作立正的立场。这次逐场通读，只摘出能从上下文确认是他说的段落，共 132 段，放在 [`corpus/conversation-excerpts/`](corpus/conversation-excerpts/)，每段带时间码和一句 AI 写的背景；嘉宾的话、说话人不确定的段落和涉及第三方私事的内容都不摘。引文与字幕逐字一致，`validate_release.py` 会逐段核对引文和时间点，对不上就不能发布。会员视频里的摘录按立正参考使用许可，公开视频里的按 CC BY 4.0。按对话的目录见 [`index/values-conversations.md`](index/values-conversations.md)。

**说明写在哪里。** 12 份对话字幕开头都加了一段说明：嘉宾是谁，字幕不标说话人，嘉宾的话归嘉宾本人、不代表立正的观点，他本人的话摘在哪里。README 新增「塑造价值观的对话」一节；嘉宾希望修改或撤下自己的部分，可以在 GitHub 开 issue，维护者会撤下并在这里说明。

**阅读地图和判断卡。** 新增[塑造价值观的对话：阅读地图](context/values-conversations-map.md)，按时间和主题梳理他在每场对话里带进去了什么、接住了什么、后来写进了哪些帖子和课。新增 8 张判断卡：科学的边界、一体与公平、「自」和「我」、自己定义意义、方法比答案重要、少证明自己、降伏其心、教孩子，依据是这些摘录和他的帖子；另给良质、指标与产出、沟通、个人品牌 4 张旧卡接上了对话里的原话。判断卡共 29 张。

**English:** At Yuzheng's request, the twelve conversations he names as formative for his values (问道 with 格桑泽仁, two with 赵智沉, one with 王路, eight with Leon) are now source material. Six were member videos already included; the transcripts of the six public ones are added under the same terms (Lizheng Reference Use License; guests keep the rights in their own words). His own turns were reviewed speaker by speaker and excerpted (132 passages in `corpus/conversation-excerpts/`); every quotation must match its transcript verbatim at the stated time, which the release validator checks. A reading map and eight new reasoning cards build on them; there are now 29 cards.

## 2026-10-04 《Growth Data Analytics Playbook》和Statsig博客文章的中文版、增长与实验判断卡

**书的中文版。** 立正和Mengying Li、Joe Kumar合著的《Growth Data Analytics Playbook》（Statsig Press，2025）有了免费中文版：AI按立正的中文习惯整本改写，保留全部框架、案例和练习，几道练习补了计算过程或注意事项。中文版在[lizheng.ai](https://www.lizheng.ai/book/growth-data-analytics-playbook)每章一页免费读，也可以下载EPUB和PDF。这里收文字，共12份（关于这本书、10章和结语），在 [`corpus/book-chapters/`](corpus/book-chapters/)，目录见 [`index/growth-data-analytics-playbook-zh.md`](index/growth-data-analytics-playbook-zh.md)。

**Statsig博客文章的中文版。** 立正2024到2025年在Statsig官方博客发表的19篇文章，同样由AI按他的中文习惯完整改写：论证、例子、数字和结论都保留，没有加原文没有的事实或经历；2篇合著文章写明了合著者，观点属于两位作者。在 [`corpus/blog-posts/`](corpus/blog-posts/)，目录见 [`index/statsig-blog.md`](index/statsig-blog.md)。

两组都按[立正参考使用许可](LICENSES/LicenseRef-Lizheng-Reference-Use-1.0.md)开放；证据权重是「核对英文原文」（`verify-original`），不能当作立正亲笔的中文。只收文字，图只保留图注。精确范围和每份文字的哈希见 [`config/chinese-editions-policy.json`](config/chinese-editions-policy.json)，导入脚本是 `scripts/import_chinese_editions.py`。

**增长与实验的判断卡和阅读地图。** 新增4张判断卡，都以立正本人主讲的视频为依据：看增长先拆账（成熟产品的活跃变化大多来自留存）、留存先定义清楚（哪群人、隔多久、做了什么才算回来）、实验的价值来自意外（大多数想法会失败，新功能默认都要测）、先把漏斗做大再抠转化率。判断卡共21张。新增[增长数据分析与实验阅读地图](context/growth-analytics-reading-map.md)，按问题把书的章节、博客文章和「课代表数据大师课」等视频连起来。

## 2026-10-03 《真本事》课程文字稿、社区新帖、统一版权、完整目录

**课程文字稿。** 作者授权把超线性学院会员课程《真本事》23 节视频课下方的文字稿补入，供检索与问答：宣导片和第 01–21 课（第 11 课分上下），约 15 万字，在 [`corpus/course-lessons/`](corpus/course-lessons/)，按课程顺序的目录见 [`index/zhenbenshi-course.md`](index/zhenbenshi-course.md)。课程视频与课件仍只对会员开放；开放的是文字，不是课程本身。精确范围和每课文字的哈希见 [`config/member-course-policy.json`](config/member-course-policy.json)，维护流程见[课程文字稿说明](docs/member-course.md)。

**社区新帖。** 补入 3 篇新帖：[《建议每个人都用Opus 5.5做一下个人主页》](corpus/community-posts/20261001-personal-homepage-with-opus-5-5-36993423.md)、[《问问立正：直接问我讲过的内容，Founding Member不限次》](corpus/community-posts/20261002-ask-lizheng-37030030.md)、[《AI替你做出来以后，你还会什么？｜哥大客座课程回放》](corpus/community-posts/20261003-columbia-ai-learning-and-judgment-20261002-37077565.md)（立正讲「假学习的终结」，鸭哥讲求职与晋升；鸭哥的部分和同学提问归他们本人）。另外重新读取了 21 篇 9 月 30 日之后改动过的帖子：多数只是更新时间变了；4 篇正文或位置有变化，其中两篇活动回放从「论坛」移到「活动回放」，链接随之更新。帖子共 252 篇，Knowledge Bank 目录 169 篇不变，英文空间没有新文章。

**判断卡接上新内容。** [判断卡](context/decision-cards.json)是问答时按问题加载的推理导航：讲清一个判断在什么条件下成立、不能推出什么，并指向该读的原文。新增 8 张《真本事》判断卡，分别是职业选择（道天地将法）、个人价值公式、少数高价值工作、三种思维、财务自由与投资、手艺与坚持、赚钱这门手艺、沟通，每张都以课文为原文依据。旧卡接上两篇新帖：「交付结果与能力增长」接上哥大讲座，「先明确内容要放大什么」接上个人主页。现在共 16 张。

**会员视频里你自己讲的部分。** 215 份会员视频字幕原先都按多人节目处理，不能当作立正的观点。逐份核对后，45 份只有立正一人讲述（比如 Marketplace 系列、高价值工作、80 分陷阱、Framing、不可规模化的事），改为本人主讲，问问立正可以引用为他的观点；会员身份和许可不变。清单见 [`config/member-solo-review.json`](config/member-solo-review.json)。其中相关的接进了判断卡，另新增一张「坏消息要说实话，也要让人接得住」（来自 Marketplace 系列），判断卡共 17 张。

**统一版权。** 资料分五类，各用各的许可，总览见 [`LICENSE.md`](LICENSE.md)，细则见 [`LICENSE-CONTENT.md`](LICENSE-CONTENT.md)：

- 立正的文字：CC BY 4.0（不变）；
- 会员内容的文字：《真本事》课程文字稿和 215 份会员视频对话字幕，从「原权利保留、没写明能做什么」改为按新的[立正参考使用许可 1.0](LICENSES/LicenseRef-Lizheng-Reference-Use-1.0.md)开放：可以阅读、搜索、放进不收费的 AI 问答工具、短引用；不能整篇转载、收费使用或训练模型；嘉宾的话仍归嘉宾；
- 他人的作品：原作者保留（不变）；
- 目录数据：CC0 1.0（不变）；
- 程序和说明文档：MIT（不变）。原来的 `LICENSE` 是 MIT 全文，GitHub 因此把整个仓库显示为 MIT；现在 MIT 全文移到 [`LICENSES/MIT.txt`](LICENSES/MIT.txt)，`LICENSE.md` 是五类资料的总览。

新增 [`REUSE.toml`](REUSE.toml)（REUSE 3.3 规范），每个文件都标明许可和权利人；`release-manifest.json` 也记录每个文件的许可。发布检查会在许可标记、许可全文或 `REUSE.toml` 不一致时失败。

**完整目录。** 新增 [`INDEX.md`](INDEX.md) 和 `index/` 下五个目录页：《真本事》按课程顺序（对应书中章节和框架），帖子、视频、英文资料与 Knowledge Bank 按年份。目录由 `scripts/build_index.py` 从 `catalog/` 生成，过期时发布检查会失败。

**搜索。** `scripts/search.py` 新增 `--type course`，以及 `--license open`（只检索可以自由再利用的资料，适合收费产品）。

**更正。** 《真本事》文字稿的授权日期是 2026-10-03，之前误记为 10-04。

**English:** Adds the lesson texts of the members-only *真本事* course (23 lessons) for retrieval and Q&A; the course videos and slides stay members-only. Adds 3 new community posts (including the companion post for the Columbia guest lecture "The End of Fake Learning") and re-reads 21 posts edited since 2026-09-30, for 252 posts in total. Adds 8 reasoning cards grounded in the course lesson texts and links two new posts into existing cards. Reviews the member video transcripts: 45 in which Yuzheng speaks alone now count as his own speech (same access and license) and feed the cards, plus one new card from the Marketplace series, for 17 cards. The repository's rights are now one scheme of five kinds: Yuzheng Sun's writing (CC BY 4.0), text from members-only content (the new Lizheng Reference Use License 1.0: read, search, use in free AI tools, quote briefly; no full republication, paid use, or model training), other people's work (original rights retained), catalog data (CC0), and code and documentation (MIT). `LICENSE.md` replaces the MIT-only `LICENSE`, `REUSE.toml` maps every file, and `INDEX.md` plus `index/` index all material. Corrects the course authorization date to 2026-10-03.

## 2026-10-02 会员字幕补充

维护者授权把218份频道会员视频字幕用于开放检索与问答：新增215份，已有3份保留原文并补上会员标记。视频目录现为760条，字幕全文421份。原视频仍需YouTube频道会员观看；开放的是这一批字幕文字，不是会员视频文件，也不改变问问立正的Superlinear Founding额度。

每份资料保留原视频与时间码、会员状态核验日期、字幕来源和校对状态。嘉宾与说话人边界未确认的对话保留原权利与归属，不能用整篇证明立正本人的立场。精确范围和输入哈希见[`config/member-video-policy.json`](config/member-video-policy.json)，维护流程见[会员字幕说明](docs/member-transcripts.md)。

## 2026-09-30 更新 / Update

这次更新把近期提问、AI 学习、技术判断、职业价值与创作的材料补进同一个可回源的底座：

- **249 篇本人发布正文**：补入 9 篇，重新读取 32 篇已有正文。近期新增包括《假学习的终结》《为什么别人的好建议，到你这里就用不上？》《AI 接过工作之后，人生的问题才刚刚开始》、Jev 技术判断，以及周洁、Ashley 和切问 02 的对话伴读。
- **551 条视频目录、206 份主讲字幕**：刷新匿名公开视频清单，补入 9 条视频、移除 1 条已不在公开清单的目录；新增 Jev 主讲视频的作者发布中文字幕，保留具体时间链接。嘉宾／未复核视频继续只提供发现元数据。
- **当前知识库目录**：Knowledge Bank 有 169 篇公开文章元数据，36 篇本人正文；已迁往 Tools 或活动回放的文章仍可通过统一帖子库找到。原有 10 条审核评论、50 篇英文社区资料和 77 份英文 AI 译稿继续保留各自的历史快照。
- **Context 组织**：新增 [8 组判断卡](context/decision-cards.json)，关联原文、适用条件、不能推出的结论与材料间张力，可供产品按问题加载。它们是 AI 整理的推理导航，不能独立充当作者立场的证据。
- **问题导航**：新增[近期阅读地图](context/recent-reading-map.md)，从“真的学会了吗”“建议为何用不上”“新技术值不值得追”“自媒体要放大什么”等问题，找到相关原文。它是 AI 编写的检索导航，不是本人确认的新理论。

文章、视频与衍生整理仍分别记录来源、时间和归属。旧材料没有因本次增量更新而被重新标成最新观点。5 条新视频的具体发布日期尚未取得可靠元数据，目录如实留空；不借它们推断当前立场。准确数量、来源快照日期与文件哈希见 [release manifest](release-manifest.json)。

**English:** This update adds 9 published first-party posts, re-reads 32 existing posts, refreshes the public video discovery catalog, and adds the author-published Chinese captions for the solo Jev presentation. Publication dates, speakers, community contributors, AI translations and syntheses retain separate provenance. The new reading map is AI-authored navigation, not independent evidence of Yuzheng's views. Rebuild downstream indexes after updating.
