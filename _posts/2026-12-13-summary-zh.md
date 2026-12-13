---
layout: default
title: "Horizon Summary: 2026-12-13 (ZH)"
date: 2026-12-13
lang: zh
---

> 从 75 条内容中筛选出 3 条重要资讯。

---

**AI 创作者雷达**
1. [OpenAI 公开模型生成的数学文稿，声称证明 abc 猜想与扩展黎曼假设](#item-ai-creator-1) ⭐️ 9.0/10
2. [MediaTek Wi-Fi 驱动被曝多个认证绕过漏洞](#item-ai-creator-2) ⭐️ 8.0/10
3. [TechCrunch 转述 WSJ：OpenAI 11 月多数营收目标未达成](#item-ai-creator-3) ⭐️ 7.0/10

---

## AI 创作者雷达

<a id="item-ai-creator-1"></a>
### [OpenAI 公开模型生成的数学文稿，声称证明 abc 猜想与扩展黎曼假设](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf) ⭐️ 9.0/10

OpenAI 在公开数学仓库新增 12 篇由内部模型生成的文稿，声称已证明 abc 猜想、沙纽尔猜想以及涵盖经典黎曼假设的扩展黎曼假设，并用 Lean 给出形式化证明。材料称麻省理工学院和滑铁卢大学的研究人员已公布独立核验结果，三项猜想的核心形式化证明通过检查，但部分扩展结论及完整代码库仍待进一步核验。社区评论提到完整 Lean 证明约 100kloc，其中 abc 部分约 27kloc、超越性部分约 70kloc（不含 mathlib）。

hackernews · asdfologist · 12月12日 18:11 · [社区讨论](https://news.ycombinator.com/item?id=50867875)

**「为何值得关注」** 这是模型生成数学文稿与大规模 Lean 形式化同时公开的一次集中发布，且材料称已有外部研究人员对核心形式化证明给出核验结果。不过，数学结论本身的正确性、扩展结论和完整代码库仍需进一步核验，发布方的声称不等于已被独立确认。

**「内容角度」** 可做角度：把“已公开的产物”和“尚未证实的结论”分开讲——梳理这批文稿包含哪些命题、Lean 形式化规模有多大、哪些部分据称已通过外部核验、哪些仍待核验，并说明仓库自述与独立验证之间的边界。

**「社区讨论」** 评论关注两点：一是这批文稿中的扩展黎曼假设证明与 Levent Alpöge 此前公布的 GRH 证明是否相互独立，有人称三周内出现两个不同的 RH 证明；二是 Alpöge 在 12 月 7 日预告用 Claude 取得相关结果但未发布完整结果，引发对其发布节奏的讨论。这些均为评论者说法，不构成对数学结论的验证。

**标签**: `#AI for mathematics`, `#Lean formalization`, `#abc conjecture`, `#Riemann Hypothesis`, `#OpenAI`

---

<a id="item-ai-creator-2"></a>
### [MediaTek Wi-Fi 驱动被曝多个认证绕过漏洞](https://www.openwall.com/lists/oss-security/2026/12/12/5) ⭐️ 8.0/10

安全研究人员 Mohammed al-Ramadany 于 12 月 12 日在 oss-security 披露，MediaTek mt\_wifi 驱动存在多个 Wi-Fi 安全漏洞，包括无需密码接入 WPA2/WPA3 网络的认证绕过、WPA3 SAE 会话密钥恢复，以及认证前触发路由器重启的拒绝服务。他在 GL.iNet GL-MT6000 路由器上测试，并称检查过的固件均未修复。MediaTek 是大量家用路由器与 AP 的 SoC 供应商，OpenWrt 生态也受影响，但受影响型号清单与厂商补丁状态尚未明确。

hackernews · throwaway887228 · 12月12日 17:42 · [社区讨论](https://news.ycombinator.com/item?id=50867581)

**「为何值得注意」** 漏洞已在公开邮件列表披露并附有作者详细技术写作，属于可复核的安全研究事实；但厂商是否已发布补丁、具体受影响型号范围仍待确认，实际影响尚不能下结论。

**「内容角度」** 可做角度：从“无需密码即可接入 WPA2/WPA3”这一披露出发，梳理作者在 GL-MT6000 上的测试条件、漏洞类型（认证绕过、SAE 密钥恢复、预认证 DoS）与当前固件修复状态，并提醒读者关注厂商补丁与受影响型号清单，而非直接给出升级或替换建议。

**「社区讨论」** 评论者指出 MediaTek 是路由器/AP 的常见 SoC 供应商、OpenWrt 也大量采用；有人提到历史上 WPS 在“关闭”状态下仍可被绕过的先例，另有评论提及 Broadcom 家用路由器 Wi-Fi 栈的类似漏洞，以及 GL.iNet MT-6000 默认 SSH 暴露的实际体验。这些多为个人观察与类比，不代表漏洞影响范围的结论。

**标签**: `#Wi-Fi安全`, `#MediaTek`, `#路由器漏洞`, `#WPA3`, `#OpenWrt`

---

<a id="item-ai-creator-3"></a>
### [TechCrunch 转述 WSJ：OpenAI 11 月多数营收目标未达成](https://techcrunch.com/2026/12/12/openai-reportedly-sees-major-revenue-slowdown/) ⭐️ 7.0/10

TechCrunch 转述《华尔街日报》报道称，OpenAI 在 11 月未达成多数营收目标：企业产品销售额比公司目标低 42%，消费者订阅也未达标，大型广告主支出增长乏力。报道给出的月度环比数据为企业客户仅增长 1%、消费者业务增长 6%，并称 GitHub、Jane Street、OpenRouter 等关键客户支出大幅下降。这些数字均来自媒体转述、非 OpenAI 官方披露，且原文被截断，降价与 GPT 6.2 发布等归因尚不完整。

rss · TechCrunch AI · 12月12日 17:27

**「为何值得注意」** 此前 WSJ 已报道 OpenAI 截至 11 月底的年化营收约为 500 亿美元，本次报道进一步指向增长在过去两个月停滞。若数据属实，这将是观察头部 AI 公司企业端变现节奏的重要信号；但目前仅为单一媒体转述，尚不能视为已确认事实。

**「内容角度」** 可做角度：以“媒体转述 vs 官方口径”为切口，梳理 WSJ 报道中 42% 企业销售缺口、1%/6% 环比增速与 GitHub 等客户支出下降这几组可核对数字，同时明确标注其为未经 OpenAI 确认的二手信息，并留出原文截断导致的归因空白。

**标签**: `#OpenAI`, `#revenue`, `#AI business`, `#enterprise AI`, `#WSJ report`

---