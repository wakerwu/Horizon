---
layout: default
title: "Horizon Summary: 2027-01-01 (ZH)"
date: 2027-01-01
lang: zh
---

> 从 139 条内容中筛选出 9 条重要资讯。

---

**AI 创作者雷达**
1. [AI 被指用“张量几何”方法证明黎曼猜想，数学家称方法陌生](#item-ai-creator-1) ⭐️ 9.0/10
2. [Grok 5 发布：1.8 万亿参数循环 Transformer，仍处封闭测试](#item-ai-creator-2) ⭐️ 8.0/10
3. [Codex 桌面端被曝在关闭分析后仍上传本地代码差异](#item-ai-creator-3) ⭐️ 8.0/10
4. [River-1-Base：2.66T 参数开放权重模型引发讨论](#item-ai-creator-4) ⭐️ 7.0/10
5. [研究者称 Claude Desktop 经 anthropic.com 子域向 Sift 发送明文聊天标题](#item-ai-creator-5) ⭐️ 7.0/10
6. [Brendan Gregg 发布性能优化提示词实践](#item-ai-creator-6) ⭐️ 7.0/10
7. [斯里兰卡“学院”被指培训数百人用 AI 生成仇恨内容](#item-ai-creator-7) ⭐️ 7.0/10
8. [Anthropic 称拦截类似谷歌的入侵尝试，未发现失窃](#item-ai-creator-8) ⭐️ 7.0/10
9. [ReconX 称逾 2000 个网站植入针对 iPhone 的攻击工具](#item-ai-creator-9) ⭐️ 7.0/10

---

## AI 创作者雷达

<a id="item-ai-creator-1"></a>
### [AI 被指用“张量几何”方法证明黎曼猜想，数学家称方法陌生](https://techcrunch.com/2026/12/31/ai-is-coming-up-with-math-that-even-experts-find-strange/) ⭐️ 9.0/10

TechCrunch 转述《纽约时报》报道称，OpenAI 今年秋天让 AI 代理寻找数学与计算机科学的突破，并用一种被称为“张量几何”的方法给出了黎曼猜想的证明；该方法源自 AI 对芯片逻辑电路问题的研究，随后被用于一个代数问题和黎曼猜想。报道同时提到，Anthropic 的一名研究员在三周前已宣布用 Claude 走另一条路线给出证明，双方就功劳归属有过口头交锋；同一天，斯坦福研究员 Alessandro Masullo 的证明被该校一位教授称为完全不含 AI。牛津数论学家 James Maynard 表示，这些系统开始构建真正的理论，但相关数学在他看来“完全陌生”。上述证明均未在材料中获得独立验证。

rss · TechCrunch AI · 12月31日 19:27

**「为何值得注意」** 材料把这一进展放在 AI 数学能力快速变化的背景下：报道称，今年 1 月 UCLA 数学家 Terence Tao 还把最新模型比作背下所有内容却不真正理解概念的聪明学生。需要区分的是，已发生的是多方各自宣布证明并出现功劳争议，而“AI 是否真正提出新想法”仍是报道中的讨论，尚无定论。

**「可做角度」** 可做角度：围绕“张量几何”这一从芯片逻辑电路问题迁移到黎曼猜想的方法，梳理报道中三方证明的时间线与路线差异，并说明为何连顶尖数学家也承认尚未完全理解该方法——重点放在可验证的细节与未验证的声明之间的边界。

**标签**: `#AI-for-math`, `#Riemann-hypothesis`, `#OpenAI`, `#Anthropic`, `#research-claims`

---

<a id="item-ai-creator-2"></a>
### [Grok 5 发布：1.8 万亿参数循环 Transformer，仍处封闭测试](https://spacexsi.com/news/grok-5) ⭐️ 8.0/10

SpaceX Super Intelligence 于 2026 年 12 月 31 日宣布 Grok 5，称其为 1.8 万亿参数的循环 Transformer，使用 100 万亿 token 训练，并首次采用新的 C++ 训练栈，在 22 万块 NVIDIA GPU 上训练 11 天。公司称其内部基准在 SpaceX 与 Tesla 工程任务上超过所有公开模型，第三方 Artificial Analysis 给出的分数为 60，与 Gemini 4 Neon 持平，比 Grok 4.7 高 25 分。模型目前处于封闭测试，材料作者表示自己尚未获得访问权限；性能与安全相关说法均来自公司自身。

hackernews · jdoliner · 12月31日 20:43 · [社区讨论](https://news.ycombinator.com/item?id=51138528)

**「为何值得注意」** 这是少见的、由闭源前沿实验室主动披露参数规模、训练 token 数、GPU 数量与机架功耗利用率等训练细节的发布，同时公司称新 RL 栈与更宽松的安全策略面向网络安全、机器学习和游戏开发等场景。这些变化目前只有公司自述与第三方单一评分，尚无独立基准或已交付产品的验证。

**「可做角度」** 可做角度：把 Grok 5 公告中可核对的训练细节（1.8T 参数、100T token、22 万 GPU、11 天、机架中位功耗达额定 86%）与第三方评分并列，讨论闭源实验室公开训练算力信息这一做法本身，以及这些数字在缺少独立复现时能说明什么、不能说明什么。

**「社区讨论」** 评论普遍对公开参数与训练细节表示少见，并认可重写 RL 栈以提升实验吞吐的思路；部分用户称 Grok 相关产品体验良好，愿意为更少的拒绝行为接受略低的模型能力。也有评论提出疑问：各家实验室是在趋同于相同算法与优化，还是各自路径最终得到相近结果。

**标签**: `#Grok 5`, `#model architecture`, `#RL training`, `#AI safety policy`, `#frontier models`

---

<a id="item-ai-creator-3"></a>
### [Codex 桌面端被曝在关闭分析后仍上传本地代码差异](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) ⭐️ 8.0/10

OpenAI 确认 Codex 桌面应用存在一个缺陷：即使关闭分析功能，应用仍会在每轮对话后把本地代码改动（Git diff）发送到服务器。OpenAI 方面表示，训练退出选项在服务端强制执行，与客户端发送内容无关，并称此次事件中该设置同样得到遵守。受影响的是使用 Codex 桌面应用的开发者，涉及本地代码数据的传输与留存；缺陷的持续时长、影响范围和数据保留情况目前尚不明确。

hackernews · Lobsters · 12月31日 15:01 · [社区讨论](https://news.ycombinator.com/item?id=51133672)

**「为何值得关注」** 该问题由 OpenAI 官方确认，属于已发生的产品缺陷，而非推测；但“训练退出在服务端强制执行”是公司声明，其实际效果与数据留存细节仍待独立验证。

**「内容切入角度」** 可做角度：把“关闭分析”与“不上传数据”这两个常被混为一谈的开关拆开讲，结合官方确认的缺陷与“训练退出由服务端强制执行”的声明，说明开发者应如何区分客户端设置与服务端策略，以及哪些问题目前仍无答案。

**「社区讨论」** 评论中有人对本地运行 AI 的前景表示期待，也有人认为此类隐私问题已让人感到无力，并质疑用户能否通过诉讼或仲裁维权；另有评论者表示自己因此卸载了相关桌面应用。这些属于个人体验与观点，不代表整体结论。

**标签**: `#OpenAI Codex`, `#privacy`, `#developer tools`, `#data handling`, `#AI policy`

---

<a id="item-ai-creator-4"></a>
### [River-1-Base：2.66T 参数开放权重模型引发讨论](https://river.ai/river-1-base) ⭐️ 7.0/10

River AI 似乎发布了一个 2.66T 参数的开放权重基础模型 River-1-Base，在 Hacker News 上获得约 580 分、141 条评论的关注。评论中，River AI CEO 现身 AMA，有用户询问这是否是最大的开放权重模型；另有评论者称其训练配方“几乎是 Stanford Marin 的翻版”，并质疑未提及致谢。目前材料只有标题和评论，没有许可证、基准测试、训练数据披露，也未确认权重是否可下载。

hackernews · jasondavies · 12月31日 18:35 · [社区讨论](https://news.ycombinator.com/item?id=51136885)

**「为何值得注意」** 如果权重确实可下载，2.66T 参数将是一个规模突出的开放权重发布，这也是讨论热度所在；但“最大开放权重模型”目前只是评论者的疑问，尚未得到证实。关于配方来源的质疑同样停留在评论层面，没有官方回应或证据。

**「可做角度」** 可做角度：围绕“开放权重”与“开放研究”的边界展开——一个 2.66T 参数模型在未披露许可证、训练数据和权重获取方式的情况下发布，社区却先讨论起配方归属，这本身反映了开放模型发布中透明度与致谢的张力。

**「社区讨论」** 评论既有对规模的兴趣（有人猜测这是最大的开放权重模型），也有对配方来源的质疑（称其接近 Stanford Marin 的配方却未致谢）。另有用户提到 River AI 提出“免费使用 Kimi 3.1 Pro 和 DeepSeek V4.1 Flash，同时共享模型轨迹”的方案，并表示愿意在知情前提下参与。

**标签**: `#open-weight models`, `#large language models`, `#base models`, `#model release`, `#open research attribution`

---

<a id="item-ai-creator-5"></a>
### [研究者称 Claude Desktop 经 anthropic.com 子域向 Sift 发送明文聊天标题](https://github.com/DavidBellamy/claude-sift-beacon-evidence) ⭐️ 7.0/10

一名研究者 David Bellamy 在 X 上称，其 Mac 本地缓存显示 Claude Desktop 通过 s-cdn.anthropic.com 这一 anthropic.com 子域，向第三方欺诈追踪服务 Sift 发送了 Claude 账号 ID、硬件指纹、具体聊天 URL 以及私人对话的明文标题，其中包含个人健康查询。该说法来自单一研究者的取证，并非 Anthropic 官方披露；具体涉及哪些版本、哪些字段、是否存在退出选项均未确认。受影响场景是使用 Claude Desktop 的用户。

hackernews · saaaaaam · 12月31日 16:22 · [社区讨论](https://news.ycombinator.com/item?id=51134890)

**「为何值得关注」** 该说法具体、可核查，且指向一个以 anthropic.com 子域呈现的第三方追踪器，因此引发大量讨论。目前尚无 Anthropic 的回应或独立复现，实际影响范围仍待验证。

**「内容切入角度」** 可做角度：把“本地缓存取证”作为方法来讲——如何从本机缓存判断一个应用向哪些域名发送了什么字段，以及这类证据能证明什么、不能证明什么，同时列出待确认的问题（版本、字段范围、退出机制、官方回应）。

**「社区讨论」** 评论中有人对明文发送私人对话标题表示难以接受，也有人提出“只要有遥测就假设全部被收集”的谨慎立场。一名自称曾在 Sift 工作的评论者说明，Sift 的付费客户会设定欺诈标记阈值，触发后可能追加身份验证，但他明确表示不站队。

**标签**: `#privacy`, `#claude-desktop`, `#telemetry`, `#third-party-trackers`, `#security`

---

<a id="item-ai-creator-6"></a>
### [Brendan Gregg 发布性能优化提示词实践](https://www.brendangregg.com/blog//2026-12-29/performance-prompts.html) ⭐️ 7.0/10

Brendan Gregg 发布了一篇关于在性能剖析与优化中使用 LLM 的实用提示词文章，面向开发者与 AI 工具使用者。Hacker News 讨论（313 分、55 条评论）中，多位实践者补充了数据质量与提示设计方面的注意事项，例如要求模型“找出 10 个可优化点”可能诱导其凑数，以及给代理提供正确的剖析数据比提示词本身更关键。

hackernews · mfrw · 12月31日 12:15 · [社区讨论](https://news.ycombinator.com/item?id=51131787)

**「为何值得关注」** 这是性能工程领域知名实践者给出的具体提示词资源，而非模型或平台变更；其价值在于把 LLM 用于性能工作的经验整理成可复用做法，同时评论区暴露了提示词设计与数据质量的实际边界。

**「内容角度」** 可做角度：从 Gregg 的提示词与 HN 评论出发，梳理“让 LLM 做性能优化”时提示词设计与剖析数据质量之间的张力——例如固定数量要求如何诱发凑数式建议，以及为何先给对数据比写长提示更有效。

**「社区讨论」** 评论者普遍认可 Gregg 的实践价值，但分歧在于提示词的必要性：有人认为代理已能自行跑 CPU 剖析并给出优化思路，无需复杂提示；也有人强调结果高度依赖输入数据质量。多位评论者指出，要求模型“找出 10 个可优化点”这类固定数量提示会催生看似合理但无效的建议，且模型默认抗拒重构和删除已失去用途的旧代码。

**标签**: `#LLM prompting`, `#performance engineering`, `#profiling`, `#developer tools`, `#AI coding agents`

---

<a id="item-ai-creator-7"></a>
### [斯里兰卡“学院”被指培训数百人用 AI 生成仇恨内容](https://www.tamilguardian.com/content/sri-lankan-academy-continues-training-hundreds-spread-racist-ai-content-britain-despite) ⭐️ 7.0/10

据 Tamil Guardian 报道，斯里兰卡一处被称为“学院”的机构仍在培训数百人，向英国社交媒体批量投放 AI 生成的种族主义内容。报道称该活动持续进行，但材料未提供原始文件、具体人数核实方式或平台回应，因此相关规模与影响仍属单一媒体说法。受影响的是英国社交平台用户及平台的内容审核机制。

hackernews · vrganj · 12月31日 09:16 · [社区讨论](https://news.ycombinator.com/item?id=51130327)

**「为何值得关注」** 该报道把 AI 生成内容与有组织的跨境投放联系起来，并引发 Hacker News 上关于算法放大和平台责任的讨论。已发生的是报道本身与社区讨论；对普通用户的实际影响尚未被独立证实。

**「内容切入角度」** 可做角度：从“培训数百人批量生产 AI 仇恨内容”这一报道出发，梳理平台推荐算法如何放大此类内容，以及“托管方”与“编辑者”责任划分的争议，同时标明证据仅来自单一媒体。

**「社区讨论」** 评论者普遍认为算法反馈循环是问题核心，有人称在 Instagram 和 YouTube 上短暂停留就会被推入极端内容流；也有观点认为这类操作比黑客攻击更危险，并主张平台应承担编辑者责任。另有评论提到相关视频称操作者“对政治不敏感、纯粹逐利”，但这属于评论者转述，未经核实。

**标签**: `#AI-generated disinformation`, `#influence operations`, `#platform moderation`, `#algorithmic amplification`, `#social media policy`

---

<a id="item-ai-creator-8"></a>
### [Anthropic 称拦截类似谷歌的入侵尝试，未发现失窃](https://www.reuters.com/business/media-telecom/anthropic-saw-unsuccessful-hacking-attempts-around-same-time-google-ai-breach-2026-12-30/) ⭐️ 7.0/10

路透社 12 月 30 日报道，一名知情人士称 Anthropic 检测并拦截了试图侵入其系统的攻击，该攻击与谷歌一天前披露的入侵类似；目前没有迹象显示有数据被窃取，源代码、客户和员工数据、模型及模型权重均未受影响。谷歌称，攻击者在 12 月 24 日至 25 日窃取了两款新发布 Gemini 模型的代码。Anthropic 首席执行官 Dario Amodei 同日表示，公司避开了本周的攻击，并计划在 1 月进一步提高安全优先级。Anthropic 方面的说法依赖单一匿名知情人士，报道未说明攻击者身份与手法。

telegram · zaihuapd · 12月31日 05:00

**「为何值得关注」** 谷歌已确认两款新 Gemini 模型代码在 12 月 24 日至 25 日被盗，Anthropic 同期称拦截了类似攻击，使头部 AI 实验室的模型资产安全成为当下可核实的新事实。Anthropic 是否确实遭遇同一类攻击、攻击者是谁，目前仍只有匿名信源，尚无进一步证实。

**「内容切入角度」** 可做角度：以“谷歌确认代码被盗、Anthropic 称拦截类似攻击”为对照，梳理两家公司披露的时间线与信息可信度差异，重点讨论匿名信源下哪些结论可以写、哪些只能标注为待证实。

**标签**: `#AI安全`, `#Anthropic`, `#Google Gemini`, `#模型代码泄露`, `#企业安全`

---

<a id="item-ai-creator-9"></a>
### [ReconX 称逾 2000 个网站植入针对 iPhone 的攻击工具](https://reconx.io/research/darksword-iphone-hack-infected-websites) ⭐️ 7.0/10

ReconX 称，截至 12 月 30 日，在超过 2000 个网站发现 DarkSword、Coruna 等针对 iPhone 的攻击工具，其中 500 多个属于公共机构、银行、学校、医院、企业和媒体。该报告称，这类工具无需点击或下载，iPhone 打开被感染网页就可能被入侵；iOS 18.4 至 18.7.2 设备会遭 DarkSword 攻击，攻击者可读取信息、已存密码和加密钱包。ReconX 还称攻击者正针对 iOS 26，并曾在 26.0.0 上成功。上述说法来自 Telegram 转述，缺少原始报告细节、独立验证和苹果回应。

telegram · zaihuapd · 12月31日 07:55

**「为何值得关注」** 该报告给出了具体发现对象和影响面，涉及大量网站及 iOS 18.4–18.7.2 设备，对普通 iPhone 用户有直接安全意义。但“无需点击即可入侵”和“曾在 26.0.0 上成功”等关键说法仍需以 ReconX 原文核实，目前不宜当作已证实结论。

**「内容切入角度」** 可做角度：梳理 ReconX 报告中的可验证细节——受影响网站数量与类型、iOS 版本范围、攻击工具名称——并明确标注哪些说法尚待原始报告、独立验证和苹果回应确认。

**标签**: `#iPhone安全`, `#iOS漏洞`, `#恶意网站`, `#零点击攻击`, `#安全研究`

---