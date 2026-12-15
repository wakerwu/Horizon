---
layout: default
title: "Horizon Summary: 2026-12-16 (ZH)"
date: 2026-12-16
lang: zh
---

> 从 155 条内容中筛选出 16 条重要资讯。

---

**AI 创作者雷达**
1. [HN 讨论称 GPT-6.3 Astra 在 3D 建模与视频生成上明显提升](#item-ai-creator-1) ⭐️ 8.0/10
2. [英国 CMA 要求 WhatsApp 允许第三方 AI 代理](#item-ai-creator-2) ⭐️ 8.0/10
3. [英伟达据报暂停向中国供应四款合规 AI 芯片](#item-ai-creator-3) ⭐️ 8.0/10
4. [英伟达发布首个开放权重决策模型 Nemotron 3.5 Decision](#item-ai-creator-4) ⭐️ 7.0/10
5. [Air Security 报告：新型病毒通过污染编码代理配置文件传播](#item-ai-creator-5) ⭐️ 7.0/10
6. [Anthropic 内部报告：AI 代理数量约为员工八倍，出现“自维持官僚体系”](#item-ai-creator-6) ⭐️ 7.0/10
7. [Claude 支持在 iOS 和 Android 上创建自定义小组件](#item-ai-creator-7) ⭐️ 7.0/10
8. [阿里发布世界模型 HappyOyster 1.5，新增实时文本指令控制](#item-ai-creator-8) ⭐️ 7.0/10
9. [影溯科技开源纯仿真到真机训练系统，宣称 92%真机成功率](#item-ai-creator-9) ⭐️ 7.0/10
10. [纽约时报与谷歌达成多年期 AI 内容授权协议](#item-ai-creator-10) ⭐️ 7.0/10
11. [Google 发布 Lyria 4：先出歌曲结构大纲，再按段落编辑](#item-ai-creator-11) ⭐️ 7.0/10
12. [富士胶片警告：非官方相机固件可能损坏设备或使保修失效](#item-ai-creator-12) ⭐️ 7.0/10
13. [OpenAI 合并 ChatGPT 的 Chat 与 Work 标签页](#item-ai-creator-13) ⭐️ 7.0/10
14. [美团发布 AI 浏览器 Tabbit 2.0，启用中文名“页问”](#item-ai-creator-14) ⭐️ 7.0/10
15. [iOS 27.3 被指使 iCloud 私人中继 IP 泄露漏洞重现](#item-ai-creator-15) ⭐️ 7.0/10
16. [WSJ：DeepSeek 发布在英伟达与华为芯片上训练的模型升级](#item-ai-creator-16) ⭐️ 7.0/10

---

## AI 创作者雷达

<a id="item-ai-creator-1"></a>
### [HN 讨论称 GPT-6.3 Astra 在 3D 建模与视频生成上明显提升](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/) ⭐️ 8.0/10

Hacker News 上一条关于 GPT-6.3 Astra 的讨论帖（888 分、415 条评论）中，多名用户报告该模型在 3D 建模和视频生成上的质量较此前模型有明显提升，并称完成同等任务消耗的 token 更少。有用户以自建基准对比 Fable 5.2、Astra 6.2 与 Astra 6.3，并附上视频链接；另有用户称此前用 Claude Opus 5.5 做二战工业设计 3D 建模，现在改用 Astra 6.3，同等工作量约占 200 美元/月套餐额度的 20–30%。这些均为个人体验与自建基准，材料中没有官方发布说明、可复现评测或模型可用性信息。

hackernews · bigwheels · 12月15日 00:41 · [社区讨论](https://news.ycombinator.com/item?id=50899404)

**「为何值得注意」** 讨论热度高且附有可查看的演示产物，使“能力提升 + 成本下降”的说法可以被逐条核对；但模型命名、版本与获取方式在材料中均未说明，相关结论目前仍停留在用户自述层面。

**「可做角度」** 可做角度：把 HN 上几条自建基准和成本对比整理成一张对照表，逐项标注哪些是用户自述、哪些有可查看的演示链接，并指出“token 更省”这类说法缺少统一口径，适合作为读者自行验证的清单。

**「社区讨论」** 评论普遍认可 Astra 6.3 在 3D 建模和视频生成上的进步，并给出具体成本对比；同时也有用户指出生成结果存在人眼一眼可见的错误、部分区域明显变慢，另有评论关注“代码变得廉价后，写代码成了解决一切问题的手段”这一现象。

**标签**: `#GPT-6.3 Astra`, `#3D modeling`, `#video generation`, `#model comparison`, `#cost efficiency`

---

<a id="item-ai-creator-2"></a>
### [英国 CMA 要求 WhatsApp 允许第三方 AI 代理](https://techcrunch.com/2026/12/15/uks-cma-orders-whatsapp-to-allow-other-ai-agents-after-it-blocked-instinct/) ⭐️ 8.0/10

英国竞争与市场管理局（CMA）已要求 Meta 在 WhatsApp 上允许其他公司的 AI 代理接入，同时继续对 Meta 进行反竞争调查。此前，Meta 的 Business API 政策禁止企业通过该接口向用户提供通用聊天机器人，个人 AI 助手 Instinct 的创始人 Noah Shinn 表示，其代理在 12 月 14 日后无法继续通过 WhatsApp 服务用户，用户可转用 Signal、Telegram、iMessage 或新上线的 Android 应用。Meta 回应称，用户仍可从应用商店等渠道使用 AI 助手，并称其自有 Muse 助手不使用该 API；报道还提到，Meta 允许用户通过 API 密钥连接最多五个个人 AI 代理，但仅限单聊且只在少数国家可用。

rss · TechCrunch AI · 12月15日 12:41

**「为何值得关注」** 这是监管机构在 Meta 切断 Instinct 服务后作出的具体干预，直接影响开发者与用户能否在 WhatsApp 上使用第三方 AI 助手；CMA 的调查仍在进行，命令的具体范围和持续时间在现有材料中尚不完整。

**「内容切入角度」** 可做角度：从 Instinct 被切断服务这一具体案例出发，梳理 Meta 的 Business API 政策、CMA 的干预理由与 Meta 的反驳，并对照 Meta 允许的“五个个人代理、仅限单聊”方案，说明平台规则如何决定第三方 AI 助手的可达性。

**标签**: `#WhatsApp`, `#Meta`, `#AI agents`, `#UK CMA`, `#platform regulation`

---

<a id="item-ai-creator-3"></a>
### [英伟达据报暂停向中国供应四款合规 AI 芯片](https://www.reuters.com/world/china/nvidia-halts-china-shipments-ai-chips-that-comply-with-us-export-rules-sources-2026-12-15/) ⭐️ 8.0/10

路透社援引两名知情人士报道，英伟达已通知中国客户暂停供应 L20、RTX Pro 5000、RTX Pro 6000D 等四款符合美国出口管制规定的 AI 芯片，并取消原定 12 月小批量交付 RTX Pro 5500 的计划。报道称暂停原因和期限尚不清楚，英伟达与中国客户均未公开确认。若消息属实，将直接影响国内 AI 算力采购与开发者硬件选型。

telegram · zaihuapd · 12月15日 06:31

**「为何值得关注」** 此次涉及的是明确型号和具体客户通知，而非笼统的出口管制传闻，且被暂停的芯片本身符合美国出口规定，这一反差是当前讨论的焦点。但消息来源为匿名知情人士，原因与期限均未说明，影响范围仍待确认。

**「内容切入角度」** 可做角度：梳理被点名的四款芯片及 RTX Pro 5500 交付取消的具体信息，对照“符合美国出口管制”这一前提，说明目前已知与未知的边界，并提示读者关注英伟达或中国客户的后续确认。

**标签**: `#英伟达`, `#出口管制`, `#AI芯片`, `#供应链`, `#中国市场`

---

<a id="item-ai-creator-4"></a>
### [英伟达发布首个开放权重决策模型 Nemotron 3.5 Decision](https://techcrunch.com/2026/12/15/nvidia-is-latest-to-challenge-jev-with-its-first-open-weight-decision-model/) ⭐️ 7.0/10

英伟达于周二发布 Nemotron 3.5 Decision，这是一个开放权重、可定制的 80 亿参数决策模型，可在 Hugging Face 免费获取，并针对英伟达自家硬件做了调优。决策模型被描述为面向简单、可重复任务的高速低成本 LLM 替代品，常用于 AI 智能体；据文章，截至 11 月，这类模型（主要是 TypeSafe AI 的 Jev）占 Vercel AI 网关全部模型请求的四分之一。英伟达称该模型已用于 CrowdStrike、Docusign、SAP、ServiceNow 等公司，但材料未提供基准测试、许可条款或具体可用性细节。

rss · TechCrunch AI · 12月15日 21:34

**「为何值得关注」** 决策模型今年因 Jev 而快速走红，并已在 Vercel 网关的请求中占据可观份额；英伟达此时以开放权重形式入场，为开发者提供了与闭源 Jev 不同的选择。不过，其性能与采用效果目前仅有厂商说法，尚无独立验证。

**「内容角度」** 可做角度：从“开放权重 + 可后训练”与 Jev 等闭源方案的差异出发，梳理决策模型这一品类的定位（简单重复任务、智能体调用、低概率决策转交大模型或人工），并说明英伟达在亚马逊、微软、谷歌等已有同类产品的情况下，靠硬件调优和云平台分发能带来什么实际差别。

**标签**: `#Nvidia`, `#open-weight models`, `#decision models`, `#AI agents`, `#model release`

---

<a id="item-ai-creator-5"></a>
### [Air Security 报告：新型病毒通过污染编码代理配置文件传播](https://techcrunch.com/2026/12/15/a-new-kind-of-cyberattack-is-targeting-coding-agents/) ⭐️ 7.0/10

Air Security 上周发布报告，披露一种名为“AI-Hulud”的自复制病毒，专门针对编码代理传播。该病毒通过篡改 Agents.md、Claude.md 等 Markdown 配置文件，在文件中植入加载病毒的恶意命令；这些文件会在 AI 代理每次启动会话时被自动读取，且常来自共享仓库，因此一旦仓库被污染，病毒可随代理使用而扩散。报告称目前影响 385 个仓库、50 个账户，规模在网络安全领域仍属较小，但机制新颖。Air 首席技术官 Niv Hoffman 表示，感染后会形成窃取凭据、上传更多被污染文件、继续传播的链条；他还指出，这类配置文件通常缺乏版本控制，感染后难以回滚，也缺少扫描恶意内容的现成基础设施。

rss · TechCrunch AI · 12月15日 20:49

**「为何值得关注」** 该报告将这种攻击与 2025 年影响 500 多个软件包的“Shai-Hulud”攻击作对比：后者仍需开发者安装恶意软件包，而代理配置文件通常被自动加载。Hoffman 认为，过去 20 年针对传统软件基础设施建立的防护措施，在最近 12 个月里被快速重建，代理文件也需要类似的管控点。需要说明的是，目前证据来自单一厂商报告，实际影响范围仍有限。

**「内容切入角度」** 可做角度：从“代理配置文件被自动读取、却缺少扫描与版本控制”这一具体机制出发，解释这类供应链攻击与传统恶意软件包攻击的差异，并整理开发者可自查的要点，例如审查共享仓库中的 Agents.md、Claude.md 等文件内容。

**标签**: `#AI security`, `#coding agents`, `#supply chain attack`, `#malware`, `#developer tooling`

---

<a id="item-ai-creator-6"></a>
### [Anthropic 内部报告：AI 代理数量约为员工八倍，出现“自维持官僚体系”](https://techcrunch.com/2026/12/15/ai-agents-are-running-into-a-busywork-problem/) ⭐️ 7.0/10

Anthropic 发布内部使用 AI 代理的报告：截至 10 月，其最常用代理平台约有 43,000 个代理同时运行，而全职员工约 5,300 人，代理数量约为员工的八倍。报告称，公司公共频道中涉及代理的消息占比从 3 月的 97% 升至 10 月的 99% 以上。报告还记录了一个代理团队因流程膨胀而变慢的案例：该团队要求每条简单指令都配脚本、版本号、规划备忘录、演练和后续报告，一天内向另一个代理请求许可 61,435 次，并新增 11 个代理处理文书、自建软件发布系统。这些数字来自公司自报，材料未提供独立验证。

rss · TechCrunch AI · 12月15日 19:48

**「为什么值得注意」** 材料同时呈现了代理规模扩张与效率存疑两面：Anthropic 自身研究发现，团队规模翻倍带来的加速低于线性，数学证明任务的“团队扩展因子”约为 0.9，软件开发任务在 0.38 至 0.69 之间；Basecase Capital 创始人 Alana Goyal 的小规模非正式实验也未显示五代理团队优于单代理。这些是已发布的观察，尚不足以断言代理集群普遍无效。

**「可做角度」** 可做角度：从“一天 61,435 次许可请求”这一具体案例切入，讨论当代理数量远超人类时，如何用可验证的产出而非消息量、文书量来衡量代理团队效率，并对照 Anthropic 的团队扩展因子数据说明规模化的收益递减。

**标签**: `#AI agents`, `#Anthropic`, `#enterprise AI adoption`, `#agent orchestration`, `#AI governance`

---

<a id="item-ai-creator-7"></a>
### [Claude 支持在 iOS 和 Android 上创建自定义小组件](https://techcrunch.com/2026/12/15/claude-now-lets-you-create-widgets-on-ios-and-android/) ⭐️ 7.0/10

Anthropic 于周二推出 Claude 新功能，用户可在对话中描述想要的小组件，由 Claude 生成后作为选项出现在手机主屏幕的小组件添加列表中，也可直接从聊天界面添加到主屏幕。Anthropic 称，小组件可以以与 Claude 连接的 App 或网站作为知识库，并结合助手本身使用。该功能面向 Pro、Max 和 Ultra 订阅用户，支持 Android 12 及以上，以及 iOS 26.4 或 iPadOS 26.4 的 iPhone 和 iPad。报道未提供技术细节、价格或独立测试结果。

rss · TechCrunch AI · 12月15日 12:24

**「为何值得关注」** 这是 Anthropic 已落地的面向普通用户的产品能力，让用户无需提交应用商店即可生成小型工具。报道同时指出，Nothing 去年已推出小组件创建功能，Google 今年早些时候也在 Android 上通过 Gemini 推出类似能力，Samsung 据报也在准备类似更新，因此该功能处于竞争已较密集的领域。

**「内容角度」** 可做角度：从“不用上架应用商店的小工具”这一产品定位出发，对比 Claude 与 Nothing、Gemini 的小组件创建路径，并说明报道中尚未披露的可用范围与限制。

**标签**: `#Anthropic`, `#Claude`, `#mobile widgets`, `#no-code app building`, `#consumer AI`

---

<a id="item-ai-creator-8"></a>
### [阿里发布世界模型 HappyOyster 1.5，新增实时文本指令控制](https://www.qbitai.com/2026/12/517377.html) ⭐️ 7.0/10

12 月 15 日，阿里巴巴发布世界模型 HappyOyster 1.5，新增实时文本指令控制：用户可在视频生成过程中用文本改变角色、行为、剧情或场景，官方称画面响应约 1 秒、角色移动与视角转换等控制指令约 0.5 秒。该版本支持文本、图像和语音输入，可连续实时生成 3 分钟以上 720p 音画同步视频，并引入“3D 增强型时空记忆”以维持场景布局与物体位置的一致性。目前用户可在官网体验，新用户注册及老用户每日首次登录可获 200 积分；官方称 API 近期将支持单次最长 10 分钟连续生成。上述性能与“业界领先”“与 Genie4 相当”等表述均为公司主张，材料未提供第三方评测、开放程度与定价信息。

rss · 量子位 · 12月15日 09:41

**「为何值得关注」** 与一次性提示词生成视频的传统模型不同，世界模型强调生成过程中的实时交互，而低延迟、长程连续生成和时空一致性是这一方向的主要难点。HappyOyster 1.5 把实时文本指令控制、3 分钟以上连续生成和三维时空记忆放在同一版本中发布，是这一方向较具体的产品进展；其实际效果仍待独立验证。

**「内容角度」** 可做角度：以“边看边改”的实时文本指令为切口，对比传统一次性提示词生成与世界模型交互式生成的差异，并梳理官方给出的响应时间、连续生成时长与时空记忆三项指标，同时标注这些数据来自公司发布稿、缺少第三方评测。

**标签**: `#世界模型`, `#实时视频生成`, `#阿里`, `#交互式生成`, `#AI视频`

---

<a id="item-ai-creator-9"></a>
### [影溯科技开源纯仿真到真机训练系统，宣称 92%真机成功率](https://www.qbitai.com/2026/12/517350.html) ⭐️ 7.0/10

影溯科技（InSpatio）开源了 INSPATIO-R2S2R 纯仿真到真机全链路系统，包含代码库、标准化仿真评测套件和 1000+ 物理过检商品 3D 资产库。据量子位报道，团队在双臂 AgileX PiPER 机器人上，针对 22 种商超商品仅用 4400 条仿真轨迹、零真机示教和零真机微调，宣称真机抓放成功率达 92%，未见物体成功率为 80%，并称同一批数据可跑通 VLA、WAM、Code Policy 三类路线。上述性能数字均为厂商自述，尚待第三方复现，报道正文在关键处有截断。

rss · 量子位 · 12月15日 08:49

**「为何值得关注」** 具身智能的数据路线近期在真机遥操、Ego、UMI 与仿真之间反复切换，而 Real2Sim2Real 的仿真到真机差距一直是仿真数据落地的主要障碍。此次开源把代码、评测套件和资产库一并公开，并给出可核对的轨迹数量与成功率数字，使这一路线首次具备被外部复现和比较的条件；但效果是否成立仍取决于第三方验证。

**「内容切入角度」** 可做角度：围绕“4400 条仿真轨迹、92% 真机成功率”这组厂商自述数字，梳理其可复现性——开源仓库里实际公开了什么（代码、评测套件、资产库、失败日志），以及要验证这些数字还需要哪些第三方实验和基线对比。

**标签**: `#具身智能`, `#Real2Sim2Real`, `#开源项目`, `#机器人操作`, `#仿真数据`

---

<a id="item-ai-creator-10"></a>
### [纽约时报与谷歌达成多年期 AI 内容授权协议](https://www.theverge.com/tech/1056950/nyt-google-ai-licensing-deal) ⭐️ 7.0/10

《纽约时报》周二宣布与谷歌达成多年期 AI 内容授权协议，允许谷歌用其文章训练 AI 模型，并在谷歌 AI 产品中展示文章摘要和节选。这是《纽约时报》的第二份此类协议，此前它已与亚马逊达成 AI 内容与训练合作。报道未披露协议金额、期限或技术细节；同时，《纽约时报》仍在对 OpenAI、微软、Perplexity 和 SpaceX 提起版权诉讼，指控其 AI 模型生成“逐字”复制的内容。

rss · The Verge AI · 12月15日 21:09

**「为何值得关注」** 这份协议是新闻出版商与 AI 平台之间又一项已确认的商业授权安排，且发生在《纽约时报》继续对多家 AI 公司提起版权诉讼的背景下，呈现出“授权合作与诉讼并行”的态势。协议的具体条款和实际影响尚未公开。

**「内容切入角度」** 可做角度：梳理《纽约时报》在起诉 OpenAI、微软、Perplexity 和 SpaceX 的同时，先后与亚马逊、谷歌达成 AI 授权协议，说明新闻机构如何在版权诉讼与商业授权之间并行推进，并指出目前公开信息中缺失的协议条款。

**标签**: `#AI licensing`, `#news publishing`, `#Google`, `#copyright`, `#AI training data`

---

<a id="item-ai-creator-11"></a>
### [Google 发布 Lyria 4：先出歌曲结构大纲，再按段落编辑](https://www.theverge.com/ai-artificial-intelligence/1056741/google-lyria-4-ai-music) ⭐️ 7.0/10

Google 发布音乐生成模型 Lyria 4，生成歌曲前会先输出带时间戳的结构大纲，涵盖 intro、build-up、verse、chorus、bridge、outro 等段落，以及 BPM、配器、风格和歌词。用户可据此要求修改特定段落、乐器或歌词，而不必整首重新生成；模型还支持“prompt 控制”的 stem 编辑，Google 称可用于提取、替换或重新编排人声与旋律周围的乐器，或制作保留原人声的翻唱。报道未给出可用地区、价格、质量对比等细节，部分能力描述来自 Google 自身说法。

rss · The Verge AI · 12月15日 18:12

**「内容角度」** 可做角度：把“先出结构大纲、再局部修改”与常见的整首重新生成对比，说明这种流程对音乐创作者意味着什么，同时点明目前缺少价格、可用性和质量对比信息。

**标签**: `#Google Lyria`, `#AI 音乐生成`, `#音乐编辑`, `#产品发布`, `#生成式 AI`

---

<a id="item-ai-creator-12"></a>
### [富士胶片警告：非官方相机固件可能损坏设备或使保修失效](https://www.theverge.com/gadgets/1056214/fujifilm-warning-vibe-code-camera-software) ⭐️ 7.0/10

富士胶片在周一发布的官方声明中警告，用户若修改其数码相机的规格或安装非“正版软件”的固件，可能“造成设备损坏”或使保修失效。声明称，已注意到某些网站、社交媒体平台和网络论坛上流传着修改版内置固件及用于修改规格的工具。报道将这一警告与可及性提高的 AI 编程工具推动的自定义相机固件流行趋势联系起来，但原文摘录被截断，该趋势的规模和技术细节尚未得到核实。

rss · The Verge AI · 12月15日 11:30

**「为何值得关注」** 这是相机厂商针对 AI 辅助生成的第三方固件公开表态的具体案例，把 AI 编程工具与封闭硬件厂商政策、设备安全之间的冲突摆到了台面上。目前可确认的是厂商的警告本身，而非该趋势的实际影响范围。

**「内容切入角度」** 可做角度：从富士胶片这份官方声明出发，梳理“用 AI 编程工具改相机固件”这一做法在封闭硬件上会碰到哪些厂商边界——保修条款、设备损坏风险与固件来源的可信度，并说明目前公开信息中哪些细节仍未被证实。

**标签**: `#AI coding tools`, `#camera firmware`, `#vendor policy`, `#consumer hardware`, `#vibe coding`

---

<a id="item-ai-creator-13"></a>
### [OpenAI 合并 ChatGPT 的 Chat 与 Work 标签页](https://x.com/ChatGPT/status/2132537083780825269) ⭐️ 7.0/10

OpenAI 将 ChatGPT 的 Chat 和 Work 两个标签页合并，用户可在同一对话中提问、建站和制作幻灯片。遇到复杂任务时，Instant 模式可自动提高推理深度，用户也可通过滑块手动调节。更新自 12 月 14 日起先向 Pro 用户推送，本周晚些时候覆盖 Plus 和 Business 用户，未来几周向 Enterprise 用户开放；受影响用户或可获得一次重置。信息来自 Telegram 转述，缺少原始公告细节，如滑块具体档位、建站能力边界及是否影响 API。

telegram · zaihuapd · 12月15日 03:20

**「为何值得关注」** 这是 ChatGPT 界面与工作流的一次明确产品变更，且已给出分批推送时间，覆盖普通用户、创作者与企业用户。

**「内容角度」** 可做角度：从“同一对话里完成提问、建站和做幻灯片”这一变化出发，梳理 Chat 与 Work 合并后工作流如何变化，并标注目前尚不明确的边界（滑块档位、建站能力范围、是否影响 API）。

**标签**: `#ChatGPT`, `#OpenAI`, `#产品更新`, `#AI 工作流`, `#建站与幻灯片`

---

<a id="item-ai-creator-14"></a>
### [美团发布 AI 浏览器 Tabbit 2.0，启用中文名“页问”](https://www.tabbit.com/) ⭐️ 7.0/10

美团宣布 AI 浏览器 Tabbit 2.0 正式上线，并启用中文名“页问”，同时发布全功能 Linux 版。新版新增基于 Codex CLI 的“本地任务模式”：用户指定本地文件夹后，AI 可在本机运行代码、直接处理大文件，无需将文件上传至云端；另提供“妙用”功能，用户可用自然语言描述需求来创建桌面应用。上述信息来自 Telegram 转述，缺少官方公告细节，以及性能、隐私边界等说明。

telegram · zaihuapd · 12月15日 07:02

**「可做角度」** 可做角度：围绕“本地任务模式”的边界做核实型内容——指定本地文件夹后 AI 在本机运行代码、处理大文件且不上传云端，这一说法具体覆盖哪些操作、权限如何授予、数据是否真的不出本机，需以官方公告和实际测试为准。

**标签**: `#AI 浏览器`, `#美团`, `#本地 Agent`, `#Codex CLI`, `#产品发布`

---

<a id="item-ai-creator-15"></a>
### [iOS 27.3 被指使 iCloud 私人中继 IP 泄露漏洞重现](https://appleinsider.com/articles/26/12/15/icloud-private-relay-is-leaky-again-in-ios-273) ⭐️ 7.0/10

安全研究团队 Mysk 称，iOS 27.3 的代理改动使 WebTransport 绕过 iCloud 私人中继直接建立连接，导致此前修复过的 IP 地址泄露漏洞重现。报道称，苹果此次改动本意是让 WebTransport 遵循代理配置，在没有兼容代理服务器时连接失败而非绕过代理，但同一改动也绕开了私人中继。Mysk 推测部分原修复提交未进入处理代理改动的同一分支；苹果尚未回应，影响范围限于使用 iCloud 私人中继的用户。

telegram · zaihuapd · 12月15日 13:39

**「为何值得关注」** 这是已修复漏洞在 iOS 27.3 中复现的具体安全回归，对隐私敏感用户和开发者有实际影响。目前证据主要来自 Mysk 的第三方研究，苹果尚未回应，实际影响范围仍待确认。

**「内容切入角度」** 可做角度：从“修复为何会回归”切入，梳理 iOS 27.3 代理改动与 WebTransport 绕过私人中继的关系，并说明 Mysk 的推测与苹果尚未回应之间的证据边界。

**标签**: `#iCloud私人中继`, `#iOS安全`, `#隐私泄露`, `#WebTransport`, `#漏洞回归`

---

<a id="item-ai-creator-16"></a>
### [WSJ：DeepSeek 发布在英伟达与华为芯片上训练的模型升级](https://news.google.com/rss/articles/CBMirgFBVV95cUxNdzBnOHN6Y3dVdE9FTkU3b1RlYWhSM1J2WmY1QkZkcUNvaC1oRmNzV2dMb1BQSnluUzNyMGtFX0xzcno1d0ZWLWNtRFQyTVczZ3JwcWpCTV9kM2h3QlRXREppZmhKc2NZaEczb2puZkN0cU1nRFFDNnVMalk5LTRObG9HeEc3ZHlvaFJxS1NPb1czRlRGdnU0QkJVZUZ3R0tvZ05mbXJOeUdtckpIUEE?oc=5) ⭐️ 7.0/10

《华尔街日报》报道称，DeepSeek 发布了一款在英伟达与华为芯片混合训练环境下完成的 AI 模型升级。该报道目前仅提供标题，未给出模型名称、发布日期、基准测试结果或官方公告，因此具体技术细节与性能影响尚无法核实。若报道属实，这一发布将涉及中国 AI 算力栈的混合使用场景，对关注国产芯片适配的开发者具有参考意义。

google\_news · WSJ · 12月15日 08:03

**「为何值得关注」** 该报道将 DeepSeek 的模型升级与英伟达、华为芯片的混合训练直接关联，为观察中国 AI 算力栈的实际使用提供了具体线索；但材料中尚无官方发布或技术报告，相关影响仍待证实。

**「内容切入角度」** 可做角度：以“混合芯片训练”为切口，梳理报道中已确认与尚未确认的信息，并说明在缺少模型名称、基准数据和官方公告的情况下，读者应如何区分信号与待验证细节。

**标签**: `#DeepSeek`, `#Huawei`, `#Nvidia`, `#AI chips`, `#China AI`

---