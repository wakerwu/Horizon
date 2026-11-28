---
layout: default
title: "Horizon Summary: 2026-11-29 (ZH)"
date: 2026-11-29
lang: zh
---

> 从 59 条内容中筛选出 6 条重要资讯。

---

**AI 创作者雷达**
1. [Hugging Face 上的恶意 GGUF 模型据称感染约 2400 名用户](#item-ai-creator-1) ⭐️ 7.0/10
2. [Unkernel：把真实 Linux 内核编译成 WebAssembly 跑在浏览器里](#item-ai-creator-2) ⭐️ 7.0/10
3. [房东 AI 助手称可延期交租，租客仍被驱逐](#item-ai-creator-3) ⭐️ 7.0/10
4. [Google Research 提出 DeepCrossAttention：称同等质量下训练最高快 3 倍](#item-ai-creator-4) ⭐️ 7.0/10
5. [中国电信开源 285B MoE 模型 Xing4.1-Preview，公开 8192 张升腾训练报告](#item-ai-creator-5) ⭐️ 7.0/10
6. [xAI 三位联创创办 Epochal，推出覆盖 30 年互联网历史的 Time Portal](#item-ai-creator-6) ⭐️ 7.0/10

---

## AI 创作者雷达

<a id="item-ai-creator-1"></a>
### [Hugging Face 上的恶意 GGUF 模型据称感染约 2400 名用户](https://malspark.com/blog/malicious-gguf-models-hugging-face/) ⭐️ 7.0/10

安全博客 Malspark 于 2026 年 11 月 28 日发布文章称，Hugging Face 上分发的恶意 GGUF 模型已感染约 2400 名用户，攻击方式涉及在聊天模板中注入隐藏指令。该数字与具体细节均来自这一家安全厂商的博客，材料中没有独立来源可供核实。受影响的是下载并运行这些 GGUF 模型的本地推理用户与开发者。

hackernews · homarp · 11月28日 11:57 · [社区讨论](https://news.ycombinator.com/item?id=50676752)

**「为何值得注意」** GGUF 模型通常以数 GB 的二进制文件形式从集中平台下载并直接执行，这一分发链条此前较少被当作攻击面讨论。需要区分的是：博客所述的感染规模属于厂商说法，尚未获得独立验证；评论中关于权重级后门的担忧目前仍是推测。

**「内容角度」** 可做角度：以“聊天模板注入”这一具体攻击面为切口，梳理从模型文件下载到本地推理执行之间，哪些环节属于可验证的攻击路径、哪些只是评论者的推测，并说明单一厂商数据在缺乏独立验证时应如何表述。

**「社区讨论」** HN 评论中，有人（mrob）指出此次利用的是聊天模板而非推理引擎漏洞或沙箱逃逸，认为只要沙箱足够强就能防御；也有人（rlt、kodoman）更担心隐藏在权重中的细微后门，以及伪装成量化的恶意模型。catlifeonmars 则提出疑问：恶意内容是否完全位于元数据文件而非权重本身，以及这种手法是否更易实施也更易检测。这些多为推测性讨论，并非已证实结论。

**标签**: `#AI security`, `#GGUF`, `#Hugging Face`, `#malicious models`, `#LLM supply chain`

---

<a id="item-ai-creator-2"></a>
### [Unkernel：把真实 Linux 内核编译成 WebAssembly 跑在浏览器里](https://unkernel.dev/) ⭐️ 7.0/10

Unkernel 项目将真实 Linux 内核编译为 WebAssembly 并在浏览器中运行，项目页面为 unkernel.dev。社区反馈称其启动速度快、Wayland 合成器性能出色，已有开发者基于它做出衍生项目 unlab（代码在 GitHub，运行于 unlab.run）。有评论指出页面本身存在一个 JavaScript 报错（构造 URL 失败），具体细节仍需核实。

hackernews · nreece · 11月28日 03:19 · [社区讨论](https://news.ycombinator.com/item?id=50674218)

**「为何值得注意」** 这是一个可验证的技术演示：真实内核而非模拟层跑在浏览器里，且已出现第三方衍生项目，说明它具备一定的可复用性。但它目前更像令人印象深刻的技术展示，尚不足以说明会改变普通用户的使用方式。

**「可做角度」** 可做角度：从“真实 Linux 内核 + WebAssembly + 浏览器”这条技术路径切入，梳理它已验证的能力（启动速度、Wayland 合成器表现）与尚未验证的部分（页面 JS 报错、实际可用边界），并对照评论中提到的 Gary Bernhardt 2014 年演讲《The Birth and Death of JavaScript》的预言式视角。

**「社区讨论」** 评论整体偏正面，认为项目有趣且启动快、Wayland 合成器性能“夸张”；有开发者据此做出 unlab 衍生项目。也有评论提出把 Windows 程序搬进浏览器的设想，另有人指出页面存在 JS 报错。这些多为个人体验与设想，不代表项目整体结论。

**标签**: `#WebAssembly`, `#Linux内核`, `#浏览器运行环境`, `#开源项目`, `#技术演示`

---

<a id="item-ai-creator-3"></a>
### [房东 AI 助手称可延期交租，租客仍被驱逐](https://drmahfouz.substack.com/p/woman-evicted-after-landlords-ai) ⭐️ 7.0/10

据 Substack 文章援引 WRAL 报道，一名租客因房东的 AI 助手以房东名义回复邮件、未披露其为 AI，并告知她可以延迟交租，最终仍被驱逐。报道称，该租客在沟通中无法判断回复者并非房东本人。事件引发关于 AI 生成官方通信责任归属的讨论，但法律结果尚未确立，细节目前来自单一二手来源。

hackernews · Tiwariparth6165 · 11月28日 01:32 · [社区讨论](https://news.ycombinator.com/item?id=50673521)

**「为何值得关注」** 该事件在 Hacker News 获得 213 分、176 条评论，讨论集中在 AI 代理代表企业对外沟通时的责任边界。已有评论援引加拿大 Moffatt v. Air Canada 案，认为企业应对其 AI 对客户所说的话负责，但本案的法律结论尚未出现。

**「内容角度」** 可做角度：从“AI 以房东名义发邮件但未披露身份”这一事实出发，梳理代理法视角下企业对其 AI 助手对外承诺应承担何种责任，并对照 Moffatt v. Air Canada 案，同时明确本案结果尚未确定。

**「社区讨论」** 评论普遍认为，企业若选择用 AI 处理官方通信，就应对其内容负责，是否披露 AI 身份并非关键；也有评论强调租客不应承担房东方错误的后果。少数评论从租客视角指出，她当时无从判断回复者不是房东本人。

**标签**: `#AI agents`, `#AI liability`, `#agency law`, `#consumer harm`, `#AI disclosure`

---

<a id="item-ai-creator-4"></a>
### [Google Research 提出 DeepCrossAttention：称同等质量下训练最高快 3 倍](https://research.google/blog/supercharging-transformer-residual-connections/) ⭐️ 7.0/10

Google Research 在官方博客中介绍了一种名为 DeepCrossAttention 的残差连接变体：标准注意力在序列的 token 之间计算，而它把注意力施加在层与层之间，让每个 token 对先前各层嵌入做动态加权混合。博客称该方法在模型质量相当的情况下最高可快 3 倍。目前这是研究博客中的技术主张，尚非已发布产品或经独立复现的基准结果。

hackernews · ComputedCamp995 · 11月27日 23:06 · [社区讨论](https://news.ycombinator.com/item?id=50672565)

**「为何值得注意」** 该帖在 Hacker News 获得 571 分、198 条评论，说明开发者对降低 Transformer 训练成本的具体架构改动有较高关注度；但讨论多集中在订阅套餐和图表形式等旁支话题，尚未出现对 3 倍加速的独立验证。

**「内容角度」** 可做角度：拆解 DeepCrossAttention 与标准残差连接的区别——注意力从“跨 token”改为“跨层”，并说明“最高 3 倍”是博客自述、缺少第三方复现，适合作为架构科普而非性能定论。

**「社区讨论」** 评论中有人讨论 Gemini Neon 的性价比与是否取消 Claude 订阅，也有人批评博客用折线图展示无时间关系的对比方法、认为应改用柱状图；还有评论推测跨层注意力可能有助于缓解“草莓问题”，但属个人猜想。

**标签**: `#transformer-architecture`, `#attention-mechanism`, `#google-research`, `#model-efficiency`, `#training-speedup`

---

<a id="item-ai-creator-5"></a>
### [中国电信开源 285B MoE 模型 Xing4.1-Preview，公开 8192 张升腾训练报告](https://www.qbitai.com/2026/11/513535.html) ⭐️ 7.0/10

中国电信开源了 285B 参数的 MoE 模型 Xing4.1-Preview，单 token 激活 17B 参数，支持百万 token 上下文，主打代码与长程 Agent 任务。模型使用 8192 张升腾 910C 和 MindSpore 完成训练，并公开了 32 页技术报告，披露架构选型、八千卡集群方案与 Agent 后训练方法。官方已开放模型权重（含 MindSpore 与 PyTorch 格式）和 API，但模型为 Preview 版本，第三方评测仅提及 SuperCLUE 2026 年 11 月榜单名次，尚无独立复现或权重可用性验证。

rss · 量子位 · 11月28日 14:12

**「为何值得关注」** 此前国产算力训练千亿级模型多停留在“成功跑通”的笼统表述，此次公开了可复核的工程细节，包括 HSDP 替代流水线并行带来 16.1%吞吐提升、整体训练系统改造带来 15%–30%端到端吞吐提升等具体数据。团队还透露正在升腾平台上训练万亿参数模型，使这份报告成为观察国产软硬件体系能否支撑更大规模训练的参照。

**「内容角度」** 可做角度：拆解这份 32 页技术报告中“为升腾 910C 定制”的具体取舍——把网络做宽做浅以喂饱矩阵算力、用 HSDP 混合分片替代流水线并行、以及 256K 上下文下 Prefill 吞吐最高 4.68 倍的仿真结果，对比哪些是已验证的工程结论、哪些仍属仿真或 Preview 阶段的待观察项。

**标签**: `#国产算力`, `#升腾`, `#开源大模型`, `#MoE架构`, `#训练技术报告`

---

<a id="item-ai-creator-6"></a>
### [xAI 三位联创创办 Epochal，推出覆盖 30 年互联网历史的 Time Portal](https://www.qbitai.com/2026/11/513507.html) ⭐️ 7.0/10

xAI 三位联创张国栋、戴自航和 Manuel Kroiss 宣布创办新公司 Epochal，并在 90 天内从零搭建出互联网时光机 Time Portal。该产品覆盖 1996 年至 2026 年的互联网历史，追踪超 7 万亿个 URL、收录超 1 万亿历史网页，最细时间粒度达分钟级。它通过搜索、网页读取和沙箱三层设计防止 AI 获取未来信息，让 AI 回到过去做预测并用真实历史结果检验。目前上线免费限量测试版，支持 API、SDK 及在线 Playground，但仅限美区使用；高级企业版需联系团队申请。据彭博社报道，张国栋自掏 1 亿美元押注新公司。

rss · 量子位 · 11月28日 12:53

**「为何值得关注」** 这是 xAI 核心创始成员离职后首次公开创业成果，且产品直接指向 AI 训练与评测中“时间泄漏”这一具体问题。团队用 347 道真实预测题做了对照测试，称接入 Time Portal 的 Agent 重测误差与当初真实预测误差的相关系数达 0.98，但该结果为公司自述，尚无第三方验证或可复核基准。

**「内容角度」** 可做角度：从“防剧透”的工程细节切入，拆解 Time Portal 如何用搜索、网页读取和沙箱三层设计堵住未来线索，并对照其自述的 347 道预测题测试结果，讨论“时间作为验证者”这一思路在 AI 评测中的实际约束与待验证之处。

**标签**: `#xAI 联创创业`, `#Epochal Time Portal`, `#AI 训练数据`, `#历史网页存档`, `#AI 预测评测`

---