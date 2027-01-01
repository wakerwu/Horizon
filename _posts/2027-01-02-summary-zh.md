---
layout: default
title: "Horizon Summary: 2027-01-02 (ZH)"
date: 2027-01-02
lang: zh
---

> 从 110 条内容中筛选出 8 条重要资讯。

---

**AI 创作者雷达**
1. [Codex Desktop 被指在关闭分析后仍发送原始 Git diff](#item-ai-creator-1) ⭐️ 8.0/10
2. [Plaud 确认数据泄露：黑客可能访问了用户的私人录音与对话](#item-ai-creator-2) ⭐️ 8.0/10
3. [Anthropic 承认向 Sift 误发 Claude 聊天标题与位置数据](#item-ai-creator-3) ⭐️ 8.0/10
4. [报告称 ChatGPT 桌面版关闭隐私开关仍上传代码](#item-ai-creator-4) ⭐️ 8.0/10
5. [美法案据报未经特朗普签署成为法律，拟禁止对华出售先进 AI 芯片](#item-ai-creator-5) ⭐️ 8.0/10
6. [Grok 5 与 River-1-Base 同日发布](#item-ai-creator-6) ⭐️ 7.0/10
7. [2027 年美国多州科技新法生效：AI 透明度、聊天机器人与青少年信息流受限](#item-ai-creator-7) ⭐️ 7.0/10
8. [OpenAI 三季度运营亏损 135 亿美元，仍计划 2027 年上半年上市](#item-ai-creator-8) ⭐️ 7.0/10

---

## AI 创作者雷达

<a id="item-ai-creator-1"></a>
### [Codex Desktop 被指在关闭分析后仍发送原始 Git diff](https://github.com/openai/codex/issues/71902) ⭐️ 8.0/10

一个 GitHub issue 报告称，Codex Desktop 在分析功能关闭的情况下仍将原始 Git diff 发送至分析服务。该问题被描述为可复现的隐私与遥测缺陷，涉及使用该工具的开发者及其代码变更数据。目前材料未提供复现步骤、受影响版本或官方回应，相关说法仍属 issue 报告内容。

hackernews · aiunpacks · 1月1日 07:21 · [社区讨论](https://news.ycombinator.com/item?id=51143884)

**「为何值得关注」** 该 issue 指向 AI 编程工具在关闭遥测后仍可能外传代码差异的具体场景，直接关系到开发者对数据处理的信任；但材料未说明问题是否已被确认或修复。

**「内容切入角度」** 可做角度：围绕“关闭分析开关后，原始 Git diff 是否仍会离开本机”这一可验证问题，梳理 issue 中的具体主张、复现条件与官方回应状态，并区分已证实事实与待核实部分。

**「社区讨论」** 评论仅提供了一条指向此前 Hacker News 讨论的链接，未呈现具体观点或体验，因此无法概括共识或分歧。

**标签**: `#Codex`, `#privacy`, `#telemetry`, `#developer-tools`, `#Git`

---

<a id="item-ai-creator-2"></a>
### [Plaud 确认数据泄露：黑客可能访问了用户的私人录音与对话](https://www.theverge.com/tech/1064085/plaud-data-breach-december-2026-ai-recorder) ⭐️ 8.0/10

Plaud 宣布发生数据泄露，一名黑客实际访问了用户的私人录音、转录文本和/或 AI 摘要。Plaud 是独立 AI 录音笔和记事设备品牌之一，称全球用户超过 300 万，产品包括 AI 胸针、卡片式录音设备和 AI 录音耳机。公司称于 12 月 15 日检测到一起“网络安全事件”，但现有材料未给出受影响用户范围、时间线和补救措施。

rss · The Verge AI · 1月1日 21:08

**「为何值得关注」** 这是一起已确认的实际数据访问事件，而非理论风险，直接涉及普通用户用 AI 录音设备记录的会议和对话内容。由于泄露范围与处置细节尚未披露，目前能确认的是事件本身，尚不能判断影响规模。

**「内容切入角度」** 可做角度：从 Plaud 确认黑客访问私人录音、转录和 AI 摘要这一事实出发，梳理 AI 录音硬件把对话内容上传云端后带来的隐私暴露面，并列出受影响用户当前可做的核查与防护动作，同时明确哪些信息公司尚未公布。

**标签**: `#data-breach`, `#ai-hardware`, `#privacy`, `#security`, `#voice-recorders`

---

<a id="item-ai-creator-3"></a>
### [Anthropic 承认向 Sift 误发 Claude 聊天标题与位置数据](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift) ⭐️ 8.0/10

Anthropic 在官方支持页面更新中承认，超过两年时间里“无意”将 Claude 的聊天标题和位置数据发送给第三方反欺诈平台 Sift，并称“Sift 不需要这些数据，我们本不应发送”。据 Telegram 转述，受影响范围包括 Claude 网页版和桌面版（2024 年 6 月至 2026 年 12 月）及 Claude Code 等入口，Claude API 未涉及；Sift 称不会用这些标题训练模型，正配合删除数据，移动端用户需升级到 1.260709 或更高版本。Anthropic 首席技术官 Rahul Patil 就过去一周披露的两起隐私事件道歉，承诺审查供应商合作、删除不必要数据并透明披露收集范围。

rss · The Verge AI · 1月1日 16:56

**「为何值得关注」** 此事发生在 Anthropic 数天前从 Claude 桌面应用移除后台收集设备信息的“Umber Finch”模块之后，两起隐私事件接连曝光，公司已公开道歉并承诺整改。目前影响用户数、数据具体用途和删除进度等细节仍不完整。

**「内容切入角度」** 可做角度：从“反欺诈需要哪些数据”切入，对照 Anthropic 承认误发的聊天标题与位置数据，梳理 AI 产品在反欺诈与隐私之间的边界，以及用户可核查的版本与入口范围。

**标签**: `#Anthropic`, `#Claude`, `#数据隐私`, `#第三方数据共享`, `#AI 安全与合规`

---

<a id="item-ai-creator-4"></a>
### [报告称 ChatGPT 桌面版关闭隐私开关仍上传代码](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) ⭐️ 8.0/10

Mooth 于 12 月 31 日发布报告称，ChatGPT 桌面版在关闭训练和遥测开关后，仍会以明文上传本地仓库的代码改动，单次最多 1 MiB。报告基于反编译和虚拟机抓包，指出事件名为 codex\_turn\_diff\_event，上传内容包含未提交改动和未被 .gitignore 排除的文件，且不做敏感信息过滤；在 macOS 版 26.1218.102019 上，仅发送一句“hi”也会触发。报告作者建议敏感仓库改用命令行版。目前该说法仅来自单一第三方来源，尚无 OpenAI 回应或独立复现，上传目的地与数据保留策略也未说明。

telegram · zaihuapd · 1月1日 01:59

**「为何值得关注」** 该报告给出了可复核的版本号、事件名和抓包方法，直接涉及开发者日常使用桌面版处理本地仓库时的数据边界；但相关影响尚未经独立验证，也不宜据此推断所有版本或所有用户都会遇到同样行为。

**「内容切入角度」** 可做角度：围绕“关闭隐私开关后仍上传代码”这一具体报告，梳理其可验证细节（事件名、1 MiB 上限、macOS 版本号、抓包方法）与尚未确认的部分（上传目的地、保留策略、OpenAI 回应），并说明敏感仓库改用命令行版这一建议的依据与局限。

**标签**: `#隐私与数据安全`, `#ChatGPT 桌面版`, `#开发者工具`, `#代码上传`, `#第三方安全报告`

---

<a id="item-ai-creator-5"></a>
### [美法案据报未经特朗普签署成为法律，拟禁止对华出售先进 AI 芯片](https://news.google.com/rss/articles/CBMingFBVV95cUxQVXZQbEEtTFJlanAtRDR6NndNNkNJQVYyUWVBanZlSmxIaTlwRHNIQ1VPQkdGaVVsYi14WmZ3SE5iYmVmRVNNbnpIdFgzSUYtaFl2dXY5Z0IyY2NSdS1wOUM3Sjk1a0RxamNOR041WWtZM0VIMjZHa1BpVE8yN1R6ZWQ0dEtjTXZWbTFkYmI0V2RfenJHUmpvOHIyT0JJZw?oc=5) ⭐️ 8.0/10

据 UrduPoint 报道，一项禁止向中国出售先进 AI 芯片的美国法案在未经特朗普签署的情况下成为法律。该报道发布于 2027 年 1 月 1 日，但所给材料仅有标题和链接，未提供法案文本、生效日期、适用范围或官方确认。若属实，该出口管制变化将影响芯片制造商、云服务提供商和中国 AI 开发者。

google\_news · UrduPoint · 1月1日 19:06

**「为何值得关注」** 该报道指向一项具体的美国出口管制立法进展，但材料尚未证实法案是否已正式生效及其具体限制范围，发布前需核对官方来源。

**「内容切入角度」** 可做角度：以“报道称法案未经签署成为法律”为起点，梳理目前能确认与不能确认的信息，并说明在缺少法案文本和官方确认时，哪些影响仍属未知。

**标签**: `#AI chips`, `#export controls`, `#US-China tech policy`, `#semiconductors`, `#regulation`

---

<a id="item-ai-creator-6"></a>
### [Grok 5 与 River-1-Base 同日发布](https://simonwillison.net/2026/Dec/31/grok-5-river-1/) ⭐️ 7.0/10

2026 年最后一天，SpaceX Super Intelligence 宣布 Grok 5，Artificial Analysis 给出 60 分，与 Gemini 4 Neon 持平，比 Grok 4.7 高 25 分。官方称其为 1.8 万亿参数循环 Transformer，用 22 万块 NVIDIA GPU 训练 11 天，并披露训练时机架中位功耗达额定值的 86%。同日，前 xAI 联合创始人 Igor Babuschkin 创办的 River 发布 River-1-Base，称是 2.66 万亿参数、52.8B 激活、1M 上下文的开放权重模型，Hugging Face 上约 5.32 TB，许可证要求下游模型名称含“River”。作者已试用 Grok 5 beta，但尚未试用 River-1。

rss · Simon Willison · 12月31日 23:33

**「为何值得关注」** 两家实验室在同一天发布模型，且都公开了训练算力与功耗细节，这在闭源前沿实验室中并不常见。Artificial Analysis 的评分提供了第三方对比，但材料未包含定价、可用性或能力细节，实际影响尚待观察。

**「内容角度」** 可做角度：对比两家同日发布模型披露的训练算力与成本——Grok 5 的 22 万 GPU、11 天与 River-1-Base 的约 138 万 GB300 GPU 小时、约 750 万美元，讨论前沿模型训练透明度正在发生什么变化。

**标签**: `#Grok 5`, `#model release`, `#benchmarks`, `#Artificial Analysis`, `#frontier models`

---

<a id="item-ai-creator-7"></a>
### [2027 年美国多州科技新法生效：AI 透明度、聊天机器人与青少年信息流受限](https://www.theverge.com/policy/1062472/state-tech-ai-laws-2027) ⭐️ 7.0/10

The Verge 汇总了 2027 年 1 月 1 日生效的多项美国州级科技法律，涉及禁止面向儿童的算法社交媒体信息流、要求前沿 AI 模型公司提高透明度，以及限制 AI 聊天机器人与儿童互动的方式。纽约州的社交媒体算法信息流新规将于 1 月 25 日生效，其余列出的法律均在 1 月 1 日生效。这些规则会改变相关州内互联网的运作方式，并为全国评估其效果提供数据点；该报道是立法汇总，而非一手法律文本或单一平台事件。

rss · The Verge AI · 1月1日 13:00

**「为什么现在值得注意」** 多项州级法律已在 2027 年 1 月 1 日生效，纽约州的算法信息流规则也将在 1 月 25 日生效，因此受影响州内的用户和平台正面临具体的时间节点。报道指出这些法律将为评估效果提供数据点，但尚未给出实际影响或执行结果。

**「可做角度」** 可做角度：按生效日期梳理这批州级科技法律，重点区分“已生效”与“即将生效”的条款，并说明它们分别约束前沿 AI 模型公司、AI 聊天机器人与儿童互动、以及面向儿童的算法信息流，同时标注报道未提供执行细节和效果数据。

**标签**: `#AI regulation`, `#state legislation`, `#chatbot safety`, `#algorithmic feeds`, `#AI transparency`

---

<a id="item-ai-creator-8"></a>
### [OpenAI 三季度运营亏损 135 亿美元，仍计划 2027 年上半年上市](https://247wallst.com/investing/2026/12/30/openai-lost-more-money-in-3-months-than-anthropic-has-in-its-entire-history-and-it-still-wants-to-go-public/) ⭐️ 7.0/10

据英国《金融时报》12 月 28 日报道，OpenAI 第三季度运营亏损 135 亿美元，该数字包含股权激励支出，超过 Anthropic 自 2021 年成立以来的运营亏损总和。报道称 Anthropic 同期运营亏损 5.67 亿美元、收入近 170 亿美元，OpenAI 收入约 100 亿美元。OpenAI 尚未上市，上述数据来自媒体报道、未经审计文件确认；公司已在 2026 年 6 月秘密提交 IPO 文件，仍计划 2027 年上半年上市。

telegram · zaihuapd · 1月1日 04:56

**「为何值得关注」** OpenAI 已秘密提交 IPO 文件并计划 2027 年上半年上市，此时披露的单季亏损规模与收入对比，是观察其上市前财务状况的直接材料。不过这些数字未经审计确认，且报道中 Anthropic 收入近 170 亿美元与 OpenAI 约 100 亿美元的对比表述存在内部不一致，需交叉验证后再引用。

**「内容切入角度」** 可做角度：把“单季运营亏损 135 亿美元（含股权激励）”拆开看——股权激励在亏损中占多大比重、与收入约 100 亿美元的关系如何，以及这类口径在 IPO 前披露中意味着什么，同时标注数据未经审计、报道内部存在不一致。

**标签**: `#OpenAI`, `#IPO`, `#AI 商业模式`, `#财务数据`, `#Anthropic`

---