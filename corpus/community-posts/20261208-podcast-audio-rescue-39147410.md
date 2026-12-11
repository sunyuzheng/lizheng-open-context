---
id: "circle-39147410"
title: "一期录坏的播客，Claude Code找来一个开源模型修好了"
source_type: "community-post"
source_url: "https://www.superlinear.academy/c/share-your-projects/podcast-audio-rescue"
published_at: "2026-12-08T14:34:41.296Z"
updated_at: "2026-12-08T15:22:18.883Z"
snapshot_at: "2026-12-11"
community_space: "Share Your Projects"
community_space_slug: "share-your-projects"
source_visibility: "public"
content_status: "current"
rights_scope: "first-party"
license: "CC-BY-4.0"
third_party_exclusions: true
contact_data_redacted: true
author: "Yuzheng Sun"
publisher: "Yuzheng Sun"
original_author: "Yuzheng Sun"
content_origin: "yuzheng-published-text"
generation_method: "not-established"
evidence_role: "published-source"
yuzheng_stance_weight: "direct-with-quotation-boundaries"
attribution_note: "发布于立正账号；发布归属不证明文字全部由本人亲笔撰写。引用、访谈嘉宾、社区提问与案例归相应作者／说话人；其中的他人主张不能直接算作立正立场。"
source_family: "https://www.superlinear.academy/c/share-your-projects/podcast-audio-rescue"
language: "zh"
source_context: "Dated published post or reply; preserve the distinction between publisher, narrator, and quoted contributor."
---

<!-- provenance:start -->
> Attribution / 归属：发布于立正账号；发布归属不证明文字全部由本人亲笔撰写。引用、访谈嘉宾、社区提问与案例归相应作者／说话人；其中的他人主张不能直接算作立正立场。
<!-- provenance:end -->

# 一期录坏的播客，Claude Code找来一个开源模型修好了

> [原文](https://www.superlinear.academy/c/share-your-projects/podcast-audio-rescue) · 2026-12-08

12月6日我去乌素的《提钱退休》做客，录完才发现，我的声音又闷又远：麦克风选错了。

我跟Claude Code说了一句「你看看有没有办法挽救」。它找来东京大学开源的一个语音修复模型，装在我的Mac上，把两个小时的人声重新合成了一遍。下面30秒，前半段是原录音，后半段是修复后：

整期回放在[这里](https://www.superlinear.academy/c/recording/wusu-lizheng-intensity)。

## 选错的那一路

我的麦克风同时接了两样东西：一路直接进电脑，一路进录机。录机是用来录高清画面的，它也会把画面和声音一起送进电脑。所以在Riverside里选麦克风，有两个选项看起来都是我那支麦克风。左边是直接进电脑的那一路，右边是从录机进来的那一路：

那天我选了右边。我以为录机往电脑送的，就是它录下来的声音，没想到这是两个单独的设置。

这个我自己很难查出来。第二天早上，我在Riverside的设备检查页把两个选项来回切，每个录一段再放出来听，把整个过程录成一段75秒的屏幕，附上一句接线说明，发给Codex问：为什么右边那一路这么差？

Codex从录屏里把三段测试的声音抽出来量音量，右边那一路的两段比左边小了一大截；又把三段调成一样响，让我排除音量的影响再听。它判断录机送进电脑的多半不是我那支麦克风，而是相机自己收的声音。我问录机上怎么改，它去查了说明书：耳机里听哪一路、录机本地录哪一路、通过HDMI往电脑送哪一路，是三个分开的设置，前两个对了，不代表第三个也对。第三个叫Audio Embed，那天没开。

所以这期录进去的，很可能是相机隔着一段距离收的声音。

## 降噪和EQ救不回来

剪片时Riverside自带的降噪已经开到最大，噪音少了，闷还在。降噪去掉的是多出来的东西，我缺的是声音本身：让人声听着清楚的那部分高频，根本没录进去。用EQ把高频往上提，提起来的多半是房间的回声。

乌素也帮我想了办法，转来一位朋友推荐的付费修音网站。朋友说：「声学重建codex做不出来，这是需要模型算法算的。」这话没错，Claude Code和Codex背后的语言模型，自己修不了声音。

## 交给Claude Code

那个网站我没用。我的直觉是，这类网站多半是在一个模型外面套一层壳，谁传上去都走同一套流程，很难照着我的情况来。

我跟Claude Code的原话是：「你看看有没有办法挽救呢？就是音质，主要是音质的问题太差了。」它找到东京大学的研究者去年开源的语音修复模型[Sidon](https://huggingface.co/sarulab-speech/sidon-v0.1)。这个模型先听出录音里说了什么、是谁在说、怎么说的，再照着这些把人声重新合成一遍，噪音和回声不跟着进去。Claude Code把它装在我的Mac上，两个小时的节目，整期过一遍十几分钟。

重新合成有个风险：声音干净了，人却不像我了。我手上正好有另一期用正常麦克风录的节目，拿它当标准，量了两样：

- 音质用微软的DNSMOS打分，它预测真人听了会给几分，满分5分。我的声音从2.60到3.34，那期正常麦克风是3.38。
- 像不像我，用声纹模型和那期的声音比。原录音的相似度是0.72，修完是0.71，基本没变。另一个开源模型Resemble Enhance也试了，声音也干净，但相似度掉到0.57，不像我了，就没用它。

我和乌素都听了前后对比，觉得可以，就换进了社区回放。

拿我自己以前的声音当标准，就是照着我的情况来。这样修出来的，大概率比那个网站更合用，能不能做成，心里也更有底。

## 修音的不是Claude Code

这期节目里我跟乌素聊过AI的本质。我说第一个是自然语言通用计算机，因为它通用，很多事不用再专门打开一个App，「你只要通过自然语言去描述你想要干什么，它就给你做出来就行了」。这个判断我2023年在[《关于ChatGPT最重要的五个问题》](https://www.superlinear.academy/c/ai-resources/chatgpt)里就写过：ChatGPT是“自然语言计算机”。

修音是个很具体的例子。一台电脑自己也不会修音，修音的是装在上面的软件。这次修音的是Sidon，Claude Code做的是电脑的活：找到这个软件，装上，跑起来，再拿我以前的声音去量结果。以前这些要会写代码的人一步一步做，这次我只说了一句话。

查原因那一步也是这样。Codex没有一个专门诊断录音设备的功能，它是把录屏里的声音抽出来量，再去翻录机的说明书。

把AI当成一台通用计算机，遇到修音这种自己不会的专业活，我的直觉就是先让它去找软件、装上，再拿我手上的东西去量。我说的对AI的体感，就是这个。

## 附录：设备和数字

- 接法：麦克风接Focusrite Scarlett 2i2声卡，声卡用USB进电脑，同时从背后的输出口接一台Atomos Ninja录机；Ninja再通过HDMI接Elgato 4K S采集卡进电脑。Riverside里的两个选项，Scarlett 2i2是直接进电脑那一路，Elgato 4K S是录机那一路。
- Codex量的音量：Scarlett那一路是−33.7 LUFS，Elgato那一路两次是−42.0和−49.7 LUFS。要让Ninja通过HDMI送出声卡的声音，在Ninja的Audio设置里打开Audio Embed，选1/2。
- Sidon是MIT协议，[论文](https://arxiv.org/abs/2509.17052)里说效果和Google内部的语音修复模型Miipher相当。
