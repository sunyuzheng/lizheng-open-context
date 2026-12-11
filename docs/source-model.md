# 来源模型

一份资料同时记录它说了什么、谁表达、何时发表、经过怎样的处理，以及可怎样使用。检索、引用和回答继承这些信息。

## 来源依据与资料版本

事实依据主要来自已发表的文章、视频和节目。Open Context统一维护它们的文本和结构化记录；引用通过来源地址及时间定位回到实际发表内容，通过版本信息回到当次使用的资料。

`published_at`记录来源的发表时间，`snapshot_at`记录采集时间，`generated_at`记录处理产物的生成时间。源文件hash固定使用过的内容；文字校准形成新的记录版本，保留其对应来源与质量状态。原稿和精校稿都以忠实保留发表内容为目的。

节目介绍、本人表达和第三方说法各自提供其所能支持的依据。介绍中的身份信息保留节目时间；发言记录支持“这个人当时这样说”，客观事实判断需要相应的事实来源。结构化记录和AI提炼都沿来源关系回查。

## 原始资料、结构化记录与提炼

原稿与忠实精校文本属于Raw层。文字、时间码、发言者、质量和版本关系保留在来源记录中；精校提高原文的可靠性。

文字稿保留当时说的话，只有一种例外：讲者对观众说怎么加入、多少钱、眼下有什么优惠，而这个安排已经不是现在的做法。今天读起来，这样的话会拿过去的安排回答现在的问题。清单在`config/outdated-statements-policy.json`，每条记下节目、起止时间、条数、那几句话的指纹和依据；公开副本在原处只留一条标记，写明讲的是哪年哪月的事、现在该看哪一页，被换掉的话不留在这一版里。讲为什么这样安排的话、带着日期的回忆、别人讲自己的经历都不进清单；只是名字或地址旧了、今天仍然对的说法也不进。译稿跟着原稿走。访谈文件里换成标记的那一条不算任何人的发言，没有发言者；文件原来的哈希和条数记在清单的`superseded_bindings`里。

```sh
python3 scripts/outdated_statements.py          # 检查
python3 scripts/outdated_statements.py --apply  # 按清单套用到本地检出
```

重新生成字幕和英文译稿的脚本写文件前会过同一条规则，发布校验每次都查；句子和清单记的指纹对不上时报错，不会换错，也不会漏换。

人物、节目、参与关系和只有标题的目录条目属于Structured层（`data_layer: structured`）。它们帮助定位资料，本身没有发言，`speaker_status`为`not-speech`。

摘要、阅读地图、主题解释和判断卡属于Derived层，记录撰写方式与来源片段，独立更新。原文和提炼分别检索：

```sh
python3 scripts/search.py "问题" --layer raw --json
python3 scripts/search.py "问题" --layer derived --json
```

同一已发表文件可以包含不同层的段落。`config/source-section-layers.json`用文件hash和实际段落分界记录这种结构；原话摘录与编者说明通过`fragment_id`关联。

## 作者与发言者

原作者、发布者、翻译者和整理者分别记录。节目参与关系属于目录数据；字幕单元记录具体发言者及确认状态（`reviewed-source-attribution`文字核对、`audio-voice-match`声纹比对、`unresolved`待核）。人物别名用于发现节目，引用采用实际发言归属。

单人主讲按整份文件归属：视频里朗读或播放的他人内容也带着立正的`speaker_id`，引用时须读懂语境。对谈原稿按字幕单元归属。

引文、提问、假设、案例和本人判断保留其语境。对“立正怎样想”的回答，使用有明确归属和日期的本人表达。跨来源综合由回答者承担，标明对应依据。

## 字段合同

| 字段组 | 字段 | 用途 |
|---|---|---|
| 身份与定位 | `id`, `source_type`, `source_url`, `source_family` | 标识资料、回查来源、关联原作及其不同版本 |
| 作者 | `author`, `publisher`, `original_author`, `original_source_url` | 保留表达、发布和原作归属 |
| 处理方式 | `content_origin`, `generation_method`, `language` | 区分本人发表、他人作品、翻译与整理 |
| 时间 | `published_at`, `generated_at`, `snapshot_at` | 分别记录发表、生成和采集时间 |
| 片段与版本 | `data_layer`, `fragment_id`, `source_snapshot_sha256` | 区分资料层，定位原文版本及片段 |
| 人物与节目 | 目录中的`entity_id`, `source_id`与参与关系；检索时提供`participant_entity_ids`, `participant_names`, `participant_aliases` | 按人物发现相关节目 |
| 发言 | `speaker_id`, `speaker_name`, `speaker_status`, `speech_act` | 记录发言者、确认状态与表达性质 |
| 使用角色 | `evidence_role`, `yuzheng_stance_weight`, `source_context` | 区分原文、参考资料、翻译、综合与目录入口 |
| 质量 | `transcript_source_kind`, `transcript_quality` | 记录字幕来源、校对阶段和待核信息 |
| 访问与权利 | `source_visibility`, `text_access`, `rights_scope`, `license` | 分开原材料的访问方式和本份文字的使用许可 |

RAG切块继承这些字段。原文与翻译按source family关联，多个片段保持各自定位。检索分数用于排序；来源角色用于决定如何引用。

## 由脚本推出的字段

同一事实只在一处维护，其他地方的副本由`scripts/derive_catalogs.py`推出，`python3 scripts/validate_release.py --write-manifest`会重新生成，副本过期时校验失败。

| 字段 | 唯一来源 |
|---|---|
| `catalog/videos.jsonl`的`guest_names` | `catalog/guests.json`的参与关系 |
| `catalog/videos.jsonl`里嘉宾节目的标题（只有目录的行） | `catalog/guests.json`的节目记录 |
| `catalog/videos.jsonl`的`dialogue_path` | `config/public-dialogue-policy.json` |
| `catalog/guests.json`参与关系的`index`（每人按节目日期从0编号） | 节目日期 |
| 组合成员（有自己页面的）在组合节目里的参与关系 | 组合的`members`与组合的参与关系 |
| `catalog/guest-names.json`（名字表） | `catalog/guests.json`与`config/speaker-names.json` |

人物的`introductions`记录节目里怎样介绍这位嘉宾：每条有节目`source_id`、一句简短介绍`text`、字幕原话`quote`、原话所在的字幕单元或时间`locator`和开始时间`start_seconds`。原话必须和公开字幕逐字一致（按单元或行连接），由校验核对；单元一律写成`youtube-…#cue-N`，单元本身只编`cue-N`的节目也这样写；介绍只能用原话里说出的事实，说的是这位嘉宾是谁（身份、在做什么），原话须是在讲这位嘉宾而不是主持人或观众自己，由AI按原话撰写，原话的识别错字可在介绍里改正。介绍反映节目当时的身份，按节目从新到旧排列；`guest_title`、`guest_company`是不带出处的目录简介，网站把它作为“简介”显示在嘉宾名字下面，节目里的介绍列在它后面。新嘉宾的简介由发布校验从节目公开简介里明写的身份自动填入，其余按`scripts/guest_profiles.py`列出的依据补写；缺简介不拦发布（见[对谈资料](dialogue-ingestion.md)）。

组合（`entity_type: group`）用`members`写明成员：每位成员有`name`，可加英文名`en_name`；成员自己有人物页时用`entity_id`指向它。组合的显示名和别名里列出的名字（「王臻 & Nick」「The Tech Roast Show（Austin、Jesse、Nikita）」）必须都是声明过的成员，校验同时检查成员确实出现在组合名字里。有人物页的成员自动列入组合的每期节目，网站的组合页和成员页互相链接；组合名字里没写成员时`members`为空列表。

名字表列出每个名字指向哪些人物：显示名、别名、括号前的本名（「硅谷徐老师（Howie Xu）」里的「硅谷徐老师」）、括号里的称呼或节目标签、组合成员的名字（有人物页的成员指向本人，其他成员指向组合），以及主持人的名字（`config/speaker-names.json`，含观众单独使用的称呼「课代表」：问题里用它指的是立正这个人，不是要找的主题）。括号里的标签和公司名同时作为区分同名者的限定词。名字的键先做NFKC和大小写折叠，再去掉空白和标点，规则与示例写在文件里，消费者按同一规则处理问题再查表。名字表只用于找人；合并或拆分身份仍要回到来源。

## 许可与版本

每份文件声明一项许可，release manifest记录其hash和许可。会员媒体的访问方式与已授权文字的开放方式分别保存；嘉宾、第三方作者和合著者的作品保留其归属。具体规则见[版权与许可](../LICENSE.md)。

数据更新在Open Context完成。消费者按commit和manifest构建可重现的副本，保存引用所用版本；实际来源、质量和许可随该版本一起进入回答。字幕结构与导入流程见[对谈资料](dialogue-ingestion.md)。

节目说明可保存在 `catalog/guests.json` 的 source.description。它讲的是这一期节目：介绍这期聊了什么的段落、嘉宾一行、发布时写的话和这一期自己的链接、章节。它有两种来历。一种是发布方在平台上发表的原文，对着平台核对过，写 metadata_verified_at；原文里已经过期的折扣码、报名、投票和招聘信息，以及别人的邮箱、微信号，整行去掉，其余不改。另一种是按这期节目的档案整理的（2026-12-03起）：介绍可以是为这期节目新写的概括，所以它不一定和平台上此刻显示的一字不差，没有对着平台核对过就不写 metadata_verified_at；这一种不带频道放在每期下面的固定内容，也不带别人的邮箱、微信号，以及已经过期的折扣码、报名、投票和招聘信息。两种都是节目目录的定位信息，不是任何人的逐句发言，不当作嘉宾或立正的原话引用。解析器把说明里讲这期节目的那部分（最多2000字）放进派生检索字段 programme_description 参与发现，回答仍由实际原稿片段支撑；不在逐字稿中复制或改写这份说明。频道放在每期视频下面的内容不算这期节目的说明，不进这个字段：按目录自动生成的那一块（两条横线之间的「嘉宾 / Guest：…」），三期以上、嘉宾各不相同的节目都带着的行（会员、课程、社区的介绍），以及链接。同一位嘉宾的系列节目共用的行保留。规则在 `scripts/search.py` 的 `programme_notes`。

## 作品和观点

[作品目录](../catalog/works.json)只列有明确关系的多版本作品。做客记录的 `source_versions`、切片的 `parent_binding`、视频的 `source_family` 与[核对过的补充关系](../config/work-links.json)共同生成目录。同名、同一嘉宾或相近日期都不足以建立关联。检索结果的 `work_id` 用于合并推荐，未登记的资料沿用来源家族或来源编号。作品下的各个入口保留自己的链接、访问要求和时间轴。伴读只帮助阅读，不能替原节目确认发言。

[观点索引](../catalog/claims.json)来自[逐条核对过的定位词](../context/claim-routes.json)。同一主题下每组检索词至少命中一个才进入候选。每个时间点带原文定位词、日期、段落编号和原文件哈希。范围描述由 AI 整理，引用时须返回原文。比较不同年份时，先核对当时在回答什么问题、适用于谁。两次讨论的条件不同，不能据此推定立正改变了立场。

新增定位词时，选择能单独确认归属的一手段落，核对前后文和引用边界。运行 `python3 scripts/validate_release.py --write-manifest` 重新生成两份目录。重复或缺失的定位词、冲突的版本归属会阻止发布。
