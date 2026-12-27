---
layout: default
title: "Horizon Summary: 2026-12-28 (ZH)"
date: 2026-12-28
lang: zh
---

> 从 117 条内容中筛选出 5 条重要资讯。

---

**AI 创作者雷达**
1. [OpenAI 称其 AI 已证明 BSD 猜想更强形式](#item-ai-creator-1) ⭐️ 8.0/10
2. [Google DeepMind 为 Gemini 部署密码分析防护](#item-ai-creator-2) ⭐️ 7.0/10
3. [小红书发布小工具官方 CLI，面向 AI Agent 开放开发与上架流程](#item-ai-creator-3) ⭐️ 7.0/10
4. [Antigravity 开放云端部署，所有用户可直接发布应用](#item-ai-creator-4) ⭐️ 7.0/10
5. [SK 海力士提前量产 HBM4E，八层 32 GB 版本先行](#item-ai-creator-5) ⭐️ 7.0/10

---

## AI 创作者雷达

<a id="item-ai-creator-1"></a>
### [OpenAI 称其 AI 已证明 BSD 猜想更强形式](https://the-decoder.com/openai-says-its-ai-has-now-solved-the-stronger-version-of-a-millennium-prize-problem/) ⭐️ 8.0/10

OpenAI 声称其内部 AI 已证明伯奇和斯温纳顿-戴尔猜想（BSD 猜想）的更强形式，该猜想是七大千禧年大奖难题之一。结果已上传至 GitHub，距其 12 月 19 日提出较弱形式证明仅隔 6 天。报道称，该模型在过程中提出两个新数学理论，其中一个横跨 4 篇配套长文；伦敦数学教授 Abhishek Saha 认为这显示出类似递归自我改进的迹象。两份证明均尚待独立审查和验证。

telegram · zaihuapd · 12月27日 13:53

**「为何值得关注」** 这是 OpenAI 在 6 天内第二次就 BSD 猜想发布证明声称，且原始材料已公开在 GitHub 上，便于数学界复核。目前尚无独立验证结果，因此只能视为待审查的声称，而非已确认的数学突破。

**「内容角度」** 可做角度：以“待验证的声称”为框架，梳理 OpenAI 两次 BSD 证明声称的时间线、GitHub 上公开的材料结构（含 4 篇配套长文），并说明独立审查需要关注什么，同时把“递归自我改进”明确标注为一位数学教授的评论而非结论。

**标签**: `#OpenAI`, `#数学证明`, `#AI科研`, `#千禧年难题`, `#待验证声称`

---

<a id="item-ai-creator-2"></a>
### [Google DeepMind 为 Gemini 部署密码分析防护](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/) ⭐️ 7.0/10

Google DeepMind 宣布已开始为最新 Gemini 模型 Carbon 和 Neon 部署密码分析防护，并更新生成式 AI 禁止使用政策，明确禁止用模型削弱广泛使用的加密方案。公司称防护预计只影响极少数特定请求，开发者仍可用 Gemini 将代码迁移到后量子加密、做安全审查，以及进行教学和数学证明生成；同时承认防护可能误拒，正在改进以减少误报。材料未说明防护如何判定、误报率数据及生效范围。

hackernews · rbinv · 12月27日 15:01 · [社区讨论](https://news.ycombinator.com/item?id=51074534)

**「为何值得注意」** 这是对 Gemini 使用边界的实质性政策变更，而非模型能力更新；材料提到美国机构 12 月 2 日呼吁加快向后量子加密迁移，但未说明两者之间的直接因果关系。

**「可做角度」** 可做角度：梳理这条政策划出的边界——哪些密码学相关用途被明确保留，哪些被禁止，以及“削弱广泛使用的加密方案”这一措辞在安全研究和算法研究中可能带来的解释空间。

**「社区讨论」** Hacker News 讨论（185 条评论）集中在政策措辞是否过宽、误报率如何，以及“减少计算复杂度类之间差距”这类表述是否会被过度解读；有评论者称 Gemini 在网络安全场景的误报相对较少，也有评论质疑政策制定中政府参与的影响。这些均为个人观点，不代表整体结论。

**标签**: `#AI安全政策`, `#密码学`, `#Gemini`, `#后量子加密`, `#模型滥用防护`

---

<a id="item-ai-creator-3"></a>
### [小红书发布小工具官方 CLI，面向 AI Agent 开放开发与上架流程](https://miniapp-sandbox.xiaohongshu.com/minitool/guide/docs/agent-setup) ⭐️ 7.0/10

小红书发布小工具官方 CLI（redminitool v0.2.2），并配套开源 Skill 与 MCP Server，支持扫码登录、本地模拟器、真机预览和传包提审，面向 AI Agent 开放开发与上架能力。个人实名号可申请开通付费与赞赏功能，但首次发布选定免费或付费模式后上线不可切换。工具容器内置 DeepSeek 等大模型接口，调用无需 API Key 且免收开发者 Token 费用，目前仍处于内测加白阶段。实测显示该 CLI 仅用于小工具开发、预览和上架管理，不支持站内搜索或笔记文案抓取。

telegram · zaihuapd · 12月27日 02:23

**「为何值得关注」** 这是平台侧把开发、预览、传包提审流程明确开放给 AI Agent 的实质变化，对做 Agent 工具链的开发者有具体意义；但影响范围集中在小红书小工具生态，内置模型接口仍在内测加白，落地细节尚不完整。

**「内容切入角度」** 可做角度：拆解 redminitool 的 CLI、Skill 与 MCP Server 分别覆盖开发、预览、提审的哪些环节，并对照“不支持站内搜索或笔记文案抓取”“首次发布后免费/付费模式不可切换”等限制，说明它适合和不适合哪些 Agent 场景。

**标签**: `#小红书`, `#AI Agent`, `#MCP`, `#开发者工具`, `#小程序生态`

---

<a id="item-ai-creator-4"></a>
### [Antigravity 开放云端部署，所有用户可直接发布应用](https://x.com/_mohansolo/status/2136898716070227969) ⭐️ 7.0/10

Google DeepMind 的 Varun Mohan 宣布，所有 Antigravity 用户可直接从 Google Cloud 远程代理部署应用，无需本地配置云工具。用户在对话中描述应用后，系统会自动配置 Cloud Run、Firestore 和 Google 登录，并生成可分享的 HTTPS 链接。符合条件的 Google AI Pro 或 Ultra 个人账号免绑信用卡，最多可免费部署 10 个线上应用。该消息来自 Telegram 转述的推文，缺少官方公告细节、适用地区与配额限制，影响范围限于 Antigravity 用户。

telegram · zaihuapd · 12月27日 03:00

**「为何值得关注」** 这是 Antigravity 从本地编码代理向云端一键部署的功能扩展，对开发者和普通用户都有明确使用意义；但免费额度与自动配置的具体限制尚未在材料中完整说明。

**「内容角度」** 可做角度：从“对话描述应用即可部署”这一流程出发，梳理 Antigravity 自动配置 Cloud Run、Firestore 与 Google 登录的具体环节，并对照 AI Pro/Ultra 账号免绑卡、最多 10 个线上应用的免费额度，说明哪些信息已确认、哪些仍待官方公告补充。

**标签**: `#Google Antigravity`, `#云端部署`, `#Google Cloud`, `#AI 编程代理`, `#开发者工具`

---

<a id="item-ai-creator-5"></a>
### [SK 海力士提前量产 HBM4E，八层 32 GB 版本先行](https://www.bloomberg.com/news/articles/2026-12-27/sk-hynix-starts-mass-output-of-hbm4e-early-amid-samsung-rivalry) ⭐️ 7.0/10

SK 海力士 12 月 27 日宣布完成下一代 AI 用 DRAM“HBM4E”开发，并比原计划提前启动量产，先行投产八层 32 GB 版本，由 8 颗 32 Gb DRAM 裸片垂直堆叠。该产品采用第六代 10 纳米级工艺 DRAM、12 纳米基底芯片和 Advanced MR-MUF 封装，公司称每引脚速度超 16 Gbps、能效较上一代 HBM4 提升逾 20%。SK 海力士 6 月已开始 12 层 48 GB 版本送样；彭博称此举正值与三星电子的竞争加剧。上述速度与能效数据为公司自述，尚无第三方测试或客户导入证据。

telegram · zaihuapd · 12月27日 06:06

**「为何值得注意」** HBM4E 从开发完成到提前量产，是 AI 算力供应链上的实质进展；但材料未提供客户导入、量产规模或价格信息，对普通用户与创作者的直接影响仍是间接的。

**「内容角度」** 可做角度：把“提前量产”拆成可核验的部分——八层 32 GB 先行、12 层 48 GB 仍在送样，以及公司自述的 16 Gbps 与能效提升，说明哪些是已发生的事实、哪些还缺第三方验证。

**标签**: `#HBM4E`, `#SK海力士`, `#AI芯片供应链`, `#DRAM`, `#半导体竞争`

---