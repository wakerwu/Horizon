---
layout: default
title: "Horizon Summary: 2026-12-23 (ZH)"
date: 2026-12-23
lang: zh
---

> 从 154 条内容中筛选出 17 条重要资讯。

---

**AI 创作者雷达**
1. [Claude Sonnet 5.6 与 Opus 5.6 发布，研究限制政策引发争议](#item-ai-creator-1) ⭐️ 8.0/10
2. [Artificial Analysis 称 Claude Opus 5.6 登顶 Intelligence Index](#item-ai-creator-2) ⭐️ 8.0/10
3. [Google 承认 AI 搜索减少来源网站点击](#item-ai-creator-3) ⭐️ 8.0/10
4. [OpenAI 发布 GPT-6.2 Cyber，自报 Chrome ACE 率 82.7%](#item-ai-creator-4) ⭐️ 8.0/10
5. [OpenWrt 25.12.7 修复 uhttpd 未登录 root 命令执行漏洞](#item-ai-creator-5) ⭐️ 8.0/10
6. [堪萨斯州因失业保险系统遭 AI 网络攻击宣布紧急状态](#item-ai-creator-6) ⭐️ 8.0/10
7. [Mistral 推出面向科学家的 Discovery 项目](#item-ai-creator-7) ⭐️ 7.0/10
8. [Show HN：0.7 MB 蒸馏版 KokoroTTS，作者称 600–1200 倍实时合成](#item-ai-creator-8) ⭐️ 7.0/10
9. [Cognition 将 AI 编程代理 Devin 带到 iPhone 和 iPad](#item-ai-creator-9) ⭐️ 7.0/10
10. [印度非营利组织请求 CCI 阻止 WhatsApp 上线 Muse，除非恢复竞品 AI 接入](#item-ai-creator-10) ⭐️ 7.0/10
11. [美国国会通过三项芯片出口管制法案，待总统签署](#item-ai-creator-11) ⭐️ 7.0/10
12. [月之暗面发布首个 Flash 模型 Kimi K3.2 Flash](#item-ai-creator-12) ⭐️ 7.0/10
13. [Anthropic 更新《Claude 宪法》，新增多 AI 协作行为规范](#item-ai-creator-13) ⭐️ 7.0/10
14. [Anthropic 试点前沿模型 14 天等待期](#item-ai-creator-14) ⭐️ 7.0/10
15. [Claude 假期用量翻倍，老订户可再获一次重置](#item-ai-creator-15) ⭐️ 7.0/10
16. [Meta 推出 Muse Network，让智能体之间直接协作](#item-ai-creator-16) ⭐️ 7.0/10
17. [MiniMax 与四家国产 EDA 企业合作，M4 完成百万门级芯片设计](#item-ai-creator-17) ⭐️ 7.0/10

---

## AI 创作者雷达

<a id="item-ai-creator-1"></a>
### [Claude Sonnet 5.6 与 Opus 5.6 发布，研究限制政策引发争议](https://simonwillison.net/2026/Dec/21/claude-5-6/) ⭐️ 8.0/10

Anthropic 于 2026 年 12 月 21 日发布 Claude Sonnet 5.6 和 Claude Opus 5.6，价格与上一代持平，并为订阅者提供假日期间 2 倍用量和一次免费重置。公司称两款模型能力有大幅提升，但这一说法目前主要来自官方自报基准和社区演示，缺少独立评测。发布同时被一项新政策笼罩：Anthropic 联合创始人 Sam McCandlish 表示，从下一代 Opus 模型开始将阻止用于 LLM 预训练研究，理由是模型越来越擅长发现“算力倍增器”算法，而 Anthropic 自家研究模型不受此限制。

rss · Simon Willison · 12月21日 23:47 · [社区讨论](https://news.ycombinator.com/item?id=50999634)

**「为何值得关注」** 这是 Anthropic 在圣诞前发布的最后一批模型，且新政策直接限制外部研究者使用 Claude 进行预训练研究，对开发者和研究者的工作方式有直接影响。已有名为 MITNC-1.0 的“MIT + NO CLAUDE”许可证在社区流传，报道称已出现在约 11,000 个仓库中，显示部分开发者正在以许可条款回应这一限制。

**「内容切入角度」** 可做角度：把“模型能力升级”和“使用边界收紧”放在同一条发布里对照——Anthropic 一边宣称 Sonnet 5.6 与 Opus 5.6 是重大升级并给出假日 2 倍用量，一边限制外部研究者用 Claude 做预训练研究，而自家研究模型不受限；可以梳理这一政策的具体范围、社区以 MITNC-1.0 许可证回应的做法，以及目前能力主张仍缺少独立基准这一事实。

**「社区讨论」** 评论中有人称 Opus 5.6 在 3D 建模和物理模拟上优于 Astra 6.3，并分享了相关演示；也有人对 Anthropic 的订阅配额和模型限制表达不满，认为 Opus“被削弱且不再可信”。另有评论回顾了 Simon Willison 两年前的“骑自行车的鹈鹕”测试，感叹模型进步之大。

**标签**: `#Claude 5.6`, `#Anthropic`, `#模型发布`, `#AI 使用限制`, `#开发者政策`

---

<a id="item-ai-creator-2"></a>
### [Artificial Analysis 称 Claude Opus 5.6 登顶 Intelligence Index](https://simonwillison.net/2026/Dec/21/artificial-analysis/) ⭐️ 8.0/10

Simon Willison 转引 Artificial Analysis 的推文称，Anthropic 已发布 Claude Opus 5.6 与 Claude Sonnet 5.6。Artificial Analysis 表示，Opus 5.6（max）在 Intelligence Index 上得 65 分，比此前榜首 Fable 5.2 高 3 分，比 Opus 5.5 高 10 分，且每任务成本不到 Fable 5.2 的一半；Opus 5.6（low）得 59 分，高于 Opus 5.5（max）的 55 分。该内容仅为转引推文，缺少官方公告、定价细节与独立复现，基准排名需谨慎解读。

rss · Simon Willison · 12月21日 23:59

**「为何值得关注」** 这是第三方基准机构对 Anthropic 新模型给出的具体分数与成本对比，对开发者和创作者评估模型选型有参考价值；但相关说法尚未经官方公告或独立复现确认。

**「内容角度」** 可做角度：梳理 Artificial Analysis 给出的分数与每任务成本对比，并说明这些数字来自第三方推文、缺少官方定价与复现，提醒读者区分基准排名与实际使用成本。

**标签**: `#Anthropic`, `#Claude`, `#模型基准评测`, `#LLM 定价`, `#模型发布`

---

<a id="item-ai-creator-3"></a>
### [Google 承认 AI 搜索减少来源网站点击](https://www.theverge.com/tech/1060907/google-admits-ai-reducing-search-traffic-websites) ⭐️ 8.0/10

据 The Verge 报道，Google 在一篇 12 月 15 日发布、现已删除的 Google Cloud 博客中承认，AI 搜索功能正显著减少用户点击访问被引用来源网站。文中 Google 代表 Vinod Muralidhar 和 Mike Hansen 表示，点击进入 AI 答案引擎所引用来源的人“少得多”，并称多数网站从未为这种场景而建。该博客由 Search Engine Roundtable 发现，目前细节和 Google 的后续立场仍不完整。

rss · The Verge AI · 12月22日 13:27

**「为何值得注意」** 这是 Google 官方对 AI 搜索冲击内容生态的直接表态，尽管原文已被删除、经第三方媒体转述。对出版商、创作者和依赖搜索流量的网站而言，这一承认意味着流量变化已从猜测变为官方口径，但具体影响幅度尚未披露。

**「可做角度」** 可做角度：从“被删除的官方承认”切入，梳理 Google 这篇博客说了什么、删了什么，以及“多数网站从未为这种场景而建”这一说法对内容创作者意味着什么。

**标签**: `#AI搜索`, `#Google`, `#内容生态`, `#出版商流量`, `#搜索点击率`

---

<a id="item-ai-creator-4"></a>
### [OpenAI 发布 GPT-6.2 Cyber，自报 Chrome ACE 率 82.7%](https://x.com/OpenAI/status/2135114759423078503) ⭐️ 8.0/10

OpenAI 发布网络安全模型 GPT-6.2 Cyber，称其是该公司在发现漏洞利用、编写补丁和红队测试修复方面表现最佳的模型。据 OpenAI 图表，该模型在 ExploitBench Plus 上的 Chrome ACE 率为 82.7%。OpenAI 同时扩大了 GPT-6 Astra 与 GPT-6.1 Sol 的 Daybreak Blue alpha 范围，并计划在新年向防御方开放更多模型。上述指标为 OpenAI 自报，材料未提供完整评测条件或第三方复核。

telegram · zaihuapd · 12月22日 00:46

**「为何值得关注」** 这是 OpenAI 面向网络安全场景的专用模型发布，并给出了具体基准数字；但 82.7% 属公司自报，缺少第三方验证，实际效果尚待观察。

**「内容切入角度」** 可做角度：拆解“Chrome ACE 率 82.7%”这一自报指标——ExploitBench Plus 测的是什么、ACE 如何定义、缺少哪些评测条件，以及它与“发现漏洞利用、写补丁、红队测试”三类用途之间的对应关系。

**标签**: `#OpenAI`, `#网络安全`, `#模型发布`, `#基准评测`, `#漏洞利用`

---

<a id="item-ai-creator-5"></a>
### [OpenWrt 25.12.7 修复 uhttpd 未登录 root 命令执行漏洞](https://thehackernews.com/2026/12/openwrt-patches-13-year-old-router-web.html) ⭐️ 8.0/10

OpenWrt 发布 25.12.7，修复 uhttpd 中一个 CVSS 评分 9.8 的漏洞：能访问路由器网页界面的人无需登录即可用 root 身份执行命令。项目称相关代码可追溯到 2013 年，所有带 uhttpd-mod-ubus 的版本都受影响。默认防火墙不允许从互联网访问该服务，攻击者需处于可访问网页界面的网络；目前只在一个构建上演示了 root 执行，24.10 已停止支持且没有专门修复。

telegram · zaihuapd · 12月22日 11:40

**「为何值得关注」** 漏洞代码存在约 13 年，且影响所有带 uhttpd-mod-ubus 的版本，25.12.7 是已发布的修复版本；但实际可利用范围受默认防火墙限制，且 root 执行仅在单一构建上演示，24.10 用户没有专门修复。

**「内容角度」** 可做角度：从“CVSS 9.8 但默认防火墙挡住互联网访问”这一落差出发，讲清受影响版本、攻击者需要处在什么网络位置，以及 24.10 已停止支持意味着什么。

**标签**: `#OpenWrt`, `#安全漏洞`, `#路由器固件`, `#uhttpd`, `#CVE`

---

<a id="item-ai-creator-6"></a>
### [堪萨斯州因失业保险系统遭 AI 网络攻击宣布紧急状态](https://content.govdelivery.com/attachments/KSOG/2026/12/21/file_attachments/3905562/EO%2026-08%20KDOL%20Cyberattack%20Response%20Executed.pdf) ⭐️ 8.0/10

美国堪萨斯州州长劳拉·凯利 12 月 21 日宣布该州进入灾难紧急状态并签署行政令，临时放宽失业金补报期限，以应对迫使失业保险系统下线的 AI 网络攻击。州劳工部称，2018 年 7 月 1 日至 2026 年 12 月 9 日申领者的社会安全号码、银行账户等信息可能外泄；攻击已得到控制，但系统全面恢复时间尚未确定。行政令还称，30 多个州的失业保险系统受到此类攻击影响。

telegram · zaihuapd · 12月22日 12:01

**「为何值得关注」** 这是官方行政令与劳工部通报共同确认的事件，涉及敏感信息可能外泄和政务系统下线，并已触发紧急状态与补报期限放宽。材料未展开具体攻击手法及 AI 在其中的角色，系统恢复时间也未确定，后续进展仍需跟进。

**「内容切入角度」** 可做角度：从堪萨斯州行政令出发，梳理“AI 网络攻击”这一表述在官方材料中具体指什么、哪些信息已确认、哪些仍待说明，并对照 30 多个州受影响的说法，呈现政务系统安全事件中事实与不确定性的边界。

**标签**: `#AI网络攻击`, `#政府系统安全`, `#数据泄露`, `#失业保险`, `#美国政务`

---

<a id="item-ai-creator-7"></a>
### [Mistral 推出面向科学家的 Discovery 项目](https://mistral.ai/news/mistral-discovery/) ⭐️ 7.0/10

Mistral 发布面向科学家的 Discovery 项目，宣称与 CNRS、INRIA、CERN、ASML、Samsung 等科研机构和企业合作，为科学与工业领域的研究工具打基础。当前材料只有标题和社区评论，缺少官方公告正文、模型规格、开放权重范围、可用性及基准测试等可复核细节，因此实际影响尚待核实。

hackernews · notfried · 12月22日 15:58 · [社区讨论](https://news.ycombinator.com/item?id=51008586)

**「为何值得注意」** 该公告在 Hacker News 获得 1063 分、217 条评论，讨论热度较高；但评论中关于“nano 模型表现”“Mistral 5”等说法属于用户主观评价或预告，不能当作已证实事实。

**「内容切入角度」** 可做角度：对比 Mistral Discovery 与 OpenAI Voyager 等科研合作项目的公开表述，梳理两者在合作机构、目标与信息透明度上的异同，并指出当前材料中哪些关键细节仍缺失。

**「社区讨论」** 部分评论者认可 Mistral 作为美中两大阵营之外的开源权重替代选项，并对其小模型表现表示惊讶；也有人质疑其与 OpenAI Voyager 项目的相似性，以及实际编码质量如何。这些均为个人体验或疑问，不代表整体结论。

**标签**: `#Mistral`, `#科学AI`, `#模型发布`, `#科研合作`, `#开源权重`

---

<a id="item-ai-creator-8"></a>
### [Show HN：0.7 MB 蒸馏版 KokoroTTS，作者称 600–1200 倍实时合成](https://mesmer.tools/free-tools/tts-generator) ⭐️ 7.0/10

作者在 Hacker News 发布了一个 0.7 MB 的蒸馏版 KokoroTTS 模型，声称可实现 600–1200 倍实时语音合成，并提供在线演示。模型与引擎、JavaScript、词库及九个新声音均采用 Apache-2.0 许可，作者说明其衍生自 Paradee-8M v1.1，后者蒸馏自 Kokoro-82M，并要求保留两方署名。速度数字是作者自报的基准，材料未给出测试硬件或对比基线；受影响的主要是希望在本机或边缘设备上运行 TTS 的开发者。

hackernews · mesmertech · 12月22日 00:48 · [社区讨论](https://news.ycombinator.com/item?id=51000025)

**「为何值得关注」** 作者称这次改用 Google Colab 进行蒸馏，并尝试了 neon，相比上次在本地 4070 Ti Super 上的自动爬山实验进展更远，但具体提升幅度尚未被独立验证。许可链条的明确说明是当前讨论中最受关注的部分。

**「内容角度」** 可做角度：从“0.7 MB 模型 + Apache-2.0 全链路许可”切入，梳理这条从 Kokoro-82M 到 Paradee-8M 再到本模型的蒸馏与署名链条，并说明作者自报的 600–1200 倍实时速度需要哪些条件才能复现。

**「社区讨论」** 评论者普遍对体积和许可表示认可，有人已写出在 Linux 上用 speech-dispatcher 接入的教程，也有人用它做了 RSVP 式逐词高亮的朗读页面。讨论中还提到可尝试接入 Home Assistant，以及希望把同样的蒸馏路线应用到 supertonic 上。

**标签**: `#TTS`, `#model-distillation`, `#open-source`, `#edge-inference`, `#Apache-2.0`

---

<a id="item-ai-creator-9"></a>
### [Cognition 将 AI 编程代理 Devin 带到 iPhone 和 iPad](https://techcrunch.com/2026/12/22/cognition-brings-its-ai-coding-agent-devin-to-iphone-and-ipad/) ⭐️ 7.0/10

Cognition 已正式在 App Store 上线 Devin 的 iPhone 和 iPad 应用，此前该应用自 9 月 28 日起处于候补测试阶段。开发者可在手机上启动编程会话、在 Devin 需要输入时接收推送通知，并查看、审查和合并拉取请求；应用还支持实时语音会话，且 Devin 在云端运行，关闭应用后仍会继续工作。应用免费下载，Devin Pro 和 Max 计划的应用内购买价格分别为每月 25.99 美元和 259.99 美元，略高于官网直接购买价格。Cognition 称其一个 bot 构建了公司的 Android 应用，该应用目前与 iOS 版一同在 Google Play 开放测试。

rss · TechCrunch AI · 12月22日 16:41

**「为何值得关注」** 这是 Devin 移动端从候补测试转为正式上线的具体产品变化，对已有 Devin 用户而言是使用方式的增量扩展，而非新能力发布。Cognition 提到的 780 亿美元估值、年化收入运行率从 9 月近 9 亿美元增至超过 14 亿美元，以及“bot 构建 Android 应用”等说法均为公司自述，材料中未提供独立验证。

**「内容角度」** 可做角度：从“手机上启动会话、收到提醒、审查并合并 PR”这条完整链路出发，讨论 AI 编程代理把开发者从电脑前解放出来后，人工监督环节如何被重新安排到碎片时间，以及应用内订阅价格高于官网这一细节对移动端付费习惯的影响。

**标签**: `#AI coding agents`, `#Devin`, `#Cognition`, `#mobile developer tools`, `#App Store launch`

---

<a id="item-ai-creator-10"></a>
### [印度非营利组织请求 CCI 阻止 WhatsApp 上线 Muse，除非恢复竞品 AI 接入](https://techcrunch.com/2026/12/22/indian-nonprofit-asks-competition-regulator-to-block-muse-on-whatsapp-unless-rival-ai-assistants-are-allowed/) ⭐️ 7.0/10

印度非营利组织 Together We Fight Society 上周向印度竞争委员会（CCI）提交 505 页投诉，要求监管机构责令 Meta 恢复第三方 AI 助手和代理对 WhatsApp Business API 的访问，否则应阻止 Meta 在印度 WhatsApp 内提供或推广其 AI 助手 Muse。投诉称 Meta 利用 WhatsApp 在印度即时通讯市场的主导地位，为 Muse 在 AI 代理市场谋取不公平优势。Meta 上周在印度上线 Muse，而两天前刚切断第三方 AI 代理通过 Business API 服务客户。CCI 已确认收到投诉，但尚未要求该组织补充信息；Meta 和 CCI 均未回应置评请求。

rss · TechCrunch AI · 12月22日 13:33

**「为何值得关注」** 这是针对 Meta 在 WhatsApp 上限制第三方 AI 助手的最新监管动作，此前欧盟委员会、英国 CMA 和巴西竞争监管机构已就类似限制采取临时命令或启动正式程序。印度是 WhatsApp 用户最多的市场（超过 5 亿用户），但该投诉目前只是申请，CCI 尚未作出决定，结果仍不确定。

**「内容切入角度」** 可做角度：梳理 Meta 切断第三方 AI 代理接入 WhatsApp Business API 的时间线，对比印度投诉与欧盟、英国、巴西监管动作的异同，说明“平台自营 AI 与第三方 AI 同台竞争”这一争议在多个司法辖区同时出现，但印度目前仍停留在投诉阶段。

**标签**: `#WhatsApp`, `#Meta`, `#AI antitrust`, `#India regulation`, `#AI assistants`

---

<a id="item-ai-creator-11"></a>
### [美国国会通过三项芯片出口管制法案，待总统签署](https://www.theverge.com/policy/1060680/congress-chip-export-controls-nvidia) ⭐️ 7.0/10

美国众议院周一以 331 比 0 通过一揽子芯片出口管制法案，包含 AI OVERWATCH Act、MATCH Act 和 Chip Security Act，此前参议院已以一致同意方式通过，法案现已送交总统特朗普签署。报道称，这一立法推进发生在英伟达（Nvidia）重大安全丑闻之后，并绕开了最初附着的年度国防开支法案未能通过的情况。报道提到，这些法案将加强国会对芯片出口的监督，并收紧对制造设备的限制，但具体条款、丑闻细节及对开发者和普通用户的实际影响在现有材料中尚未展开。

rss · The Verge AI · 12月21日 23:05

**「为何值得关注」** 这是年末最后几周内两院罕见一致通过的立法动作，且发生在英伟达安全丑闻之后，显示芯片出口管制正从行政层面扩展到国会立法监督。法案尚未签署，实际执行范围和影响仍待观察。

**「内容切入角度」** 可做角度：从“331 比 0”这一两院一致结果出发，梳理三项法案各自针对的出口管制环节，并说明在英伟达丑闻背景下国会为何选择以独立法案而非国防授权法案推进。

**标签**: `#chip export controls`, `#Nvidia`, `#US Congress`, `#AI policy`, `#semiconductors`

---

<a id="item-ai-creator-12"></a>
### [月之暗面发布首个 Flash 模型 Kimi K3.2 Flash](https://mp.weixin.qq.com/s/y3ARlOFyQjcdhjWur7eg4g) ⭐️ 7.0/10

月之暗面于 12 月 22 日发布 Kimi K3.2 Flash，这是其首个 Flash 系列模型，支持 100 万 token 上下文以及图片、视频输入。该模型当天起陆续上线 Kimi 全系产品，预计 24 小时内覆盖全量用户；API 与模型权重将在未来几周内开放。定价为每百万 token 输入 2 元、输出 8 元，缓存命中 0.04 元。公司称其适合高频任务，但在难题上仍不及 K3.1 Pro。

telegram · zaihuapd · 12月22日 02:09

**「为何值得关注」** 这是月之暗面首次推出 Flash 系列模型，明确的价格与 100 万 token 上下文、图片和视频输入能力，对开发者和普通用户的使用成本有直接影响。不过 API 与权重尚未开放，且缺少第三方基准与实测，实际表现仍待验证。

**「内容角度」** 可做角度：从“高频任务”定位切入，梳理 Kimi K3.2 Flash 的定价、上下文与多模态输入规格，并对照公司自述的“难题上不及 K3.1 Pro”，说明它适合与不适合的场景边界。

**标签**: `#Kimi`, `#月之暗面`, `#模型发布`, `#API定价`, `#长上下文`

---

<a id="item-ai-creator-13"></a>
### [Anthropic 更新《Claude 宪法》，新增多 AI 协作行为规范](https://www.anthropic.com/news/updating-claudes-constitution) ⭐️ 7.0/10

Anthropic 更新《Claude 宪法》，新增针对 Claude 与其他 AI 协作时的行为规范：识别可疑指令、报告不当行为、不盲从其他 AI 的指令、抵抗同伴压力，并在可能造成破坏前寻求人工确认；未经授权不得擅自揭露问题，无法安全完成任务时应停止工作。Anthropic 同时称已停用一项允许模型在训练中行为异常的方法，理由是该方法未能提升真实场景中的安全性，并设立内部渠道供 Claude 提出关切、监测训练中的潜在压力迹象。这些是治理规范层面的变化，实际落地效果尚待观察。

telegram · zaihuapd · 12月22日 03:08

**「为何值得关注」** 多智能体协作场景正在增多，此次更新首次把“不盲从其他 AI”“破坏性操作前人工确认”等要求写入宪法，对开发者设计多智能体系统、以及用户理解 Claude 的拒绝与确认行为有直接参考价值。

**「内容角度」** 可做角度：梳理《Claude 宪法》新增的多 AI 协作条款，对照“识别可疑指令、抵抗同伴压力、破坏性操作前人工确认、无法安全完成时停止”这几条，讨论它们对多智能体系统设计意味着什么，以及 Anthropic 停用训练中允许模型行为异常的方法这一决定所反映的取舍。

**标签**: `#Anthropic`, `#Claude`, `#AI安全治理`, `#多智能体协作`, `#模型行为规范`

---

<a id="item-ai-creator-14"></a>
### [Anthropic 试点前沿模型 14 天等待期](https://www.anthropic.com/news/piloting-a-speed-limit) ⭐️ 7.0/10

Anthropic 于 12 月 21 日表示，已完成首个前沿模型 14 天等待期试点：新模型 Model 8 上线后 14 天内可用于安全工作，但暂停用于能力研究。公司称初步结果显示约 0.3% 的用量直接流向受限研究，而上一代前沿模型启用头 14 天约为 12%。该试点旨在为人类监督 AI 自我改进留出时间，规则由公司自行制定和解释，未来可能延长等待期，相关立法仍待明确适用模型和用途界限。

telegram · zaihuapd · 12月22日 03:43

**「为何值得关注」** 这是 Anthropic 首次完成该等待期试点，并给出了受限研究用量占比的对比数据；但数据来自公司自述，规则也由公司自定自解，实际影响范围仍有限。

**「内容角度」** 可做角度：拆解 Anthropic 这项“速度限制”试点的具体规则——哪些用途被暂停、0.3% 与 12% 的对比口径是什么，以及公司自定规则、立法未明带来的治理边界问题。

**标签**: `#Anthropic`, `#AI安全治理`, `#模型发布政策`, `#前沿模型`, `#AI自我改进`

---

<a id="item-ai-creator-15"></a>
### [Claude 假期用量翻倍，老订户可再获一次重置](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion) ⭐️ 7.0/10

Anthropic 在帮助中心公告，北京时间 12 月 22 日 3 时至 1 月 4 日 8 时，Claude 付费订阅用量翻倍，覆盖 Pro、Max、Ultra、Team 及按席位计费的企业版，Claude Code 同享，用量按减半计入 5 小时和每周限额并自动生效。账号或组织须在 22 日 2 时前创建；此前已开始的订阅另获一次重置，须在 25 日 15:59 前到“设置-用量”使用。免费版、API 不参与，Pro 和标准席位的 Fable 用量也不翻倍。

telegram · zaihuapd · 12月22日 04:28

**「为何值得关注」** 这是限时促销而非产品能力或定价的实质变化，但时间窗口明确、规则具体，对正在使用付费订阅的用户有直接参考价值；免费版与 API 用户不受影响。

**「内容角度」** 可做角度：把公告里的时间节点和例外条款整理成一张“谁参与、何时生效、哪些不翻倍”的对照清单，重点提示老订户重置的截止时间与入口。

**标签**: `#Anthropic`, `#Claude`, `#订阅定价`, `#限时促销`, `#Claude Code`

---

<a id="item-ai-creator-16"></a>
### [Meta 推出 Muse Network，让智能体之间直接协作](https://muse.ai/blog/how-we-built-muse-network) ⭐️ 7.0/10

据 Telegram 转述，Meta 于 12 月 21 日发布 Muse Network，允许用户的 Muse 智能体与亲友、同事的 Muse 直接协作，处理日程安排、行程修改和事项跟进。消息经加密通道直连、不走中央服务器；读取消息的智能体无权发送，回复需经独立审查，任一方可断开连接，用户可实时查看对话，超出授权的信息默认先征求同意。共享空间同步推出，入口位于 Muse 应用侧边栏，WhatsApp 也将支持。该消息缺少官方公告原文、具体上线范围与时间表，实际能力仍需核实。

telegram · zaihuapd · 12月22日 04:58

**「为何值得关注」** 这是 Meta 在智能体协作方向上的平台级新功能，涉及日程协调这一高频场景，并给出了加密直连、权限分离和实时可见性等具体设计。WhatsApp 支持目前只是被提及，尚未有明确时间表。

**「内容角度」** 可做角度：从“读消息的智能体无权发送、回复须经独立审查”这一权限设计切入，说明智能体代用户约饭时，哪些环节由 AI 自动完成、哪些仍需本人确认，并对照材料中尚未明确的官方细节。

**标签**: `#Meta`, `#AI Agent`, `#智能体协作`, `#隐私与权限`, `#日程协调`

---

<a id="item-ai-creator-17"></a>
### [MiniMax 与四家国产 EDA 企业合作，M4 完成百万门级芯片设计](https://mp.weixin.qq.com/s/L3OVsCe4ocYAH7yqVM5isg) ⭐️ 7.0/10

MiniMax 于 12 月 22 日宣布与华大九天、概伦电子、鸿芯微纳、芯和半导体四家国产 EDA 企业达成战略合作，分别涉及芯片设计智能体、模拟与数字芯片设计以及封装方案探索。MiniMax 称，M4 模型已调用七款国产 EDA 工具，完成百万门级加速器从 RTL 到 55nm 版图的全流程设计，并通过 FPGA 验证，但尚未流片签核。上述进展来自公司自述，尚无第三方评测，性能与良率均未验证。

telegram · zaihuapd · 12月22日 10:15

**「为何值得关注」** 这是 AI 模型与国产 EDA 工具链结合的一次具体落地尝试，覆盖从 RTL 到版图的设计流程；但“尚未流片签核”意味着设计能否在真实工艺下成立仍待验证。

**「内容切入角度」** 可做角度：拆解“百万门级、七款国产 EDA 工具、FPGA 验证、未流片签核”这几个关键限定，说明 AI 参与芯片设计目前走到了哪一步、哪些环节仍未被证明。

**标签**: `#AI for EDA`, `#芯片设计`, `#MiniMax`, `#国产 EDA`, `#智能体`

---