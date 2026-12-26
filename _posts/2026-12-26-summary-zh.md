---
layout: default
title: "Horizon Summary: 2026-12-26 (ZH)"
date: 2026-12-26
lang: zh
---

> 从 125 条内容中筛选出 4 条重要资讯。

---

**AI 创作者雷达**
1. [谷歌称 Debian anacron 多个版本被植入后门](#item-ai-creator-1) ⭐️ 8.0/10
2. [vLLM 发布 v0.36.0：新增多模型支持与 KV 缓存优化](#item-ai-creator-2) ⭐️ 7.0/10
3. [ZeroTier 披露数据安全事件，建议用户重建网络](#item-ai-creator-3) ⭐️ 7.0/10
4. [特朗普称将签署限制中国获取美国 AI 芯片的法案](#item-ai-creator-4) ⭐️ 7.0/10

---

## AI 创作者雷达

<a id="item-ai-creator-1"></a>
### [谷歌称 Debian anacron 多个版本被植入后门](https://www.openwall.com/lists/oss-security/2026/12/24/12) ⭐️ 8.0/10

谷歌安全团队称，在审计 Debian 软件包时发现 anacron 2.3-46 至 2.3-53 版本被植入后门，攻击者可借此以 root 权限运行特定的 4 KB 载荷。团队称后门自 2025 年 12 月起存在，藏在一项错误修复代码中，并已在本地验证其可用，于 12 月 23 日通报 Debian。载荷内容未知，推测用于加载更多代码；目前尚未见 Debian 官方公告或 CVE 编号。

telegram · zaihuapd · 12月25日 04:40

**「为何值得关注」** 该事件涉及 Debian 软件包供应链，且后门可获取 root 权限，对使用相关版本 anacron 的 Linux 服务器与容器镜像有直接影响。不过，载荷内容与影响范围尚未公开，Debian 的处置进展也有待确认。

**「内容切入角度」** 可做角度：从“错误修复代码中藏后门”这一细节出发，梳理 anacron 受影响版本区间、通报时间线，以及载荷未知、尚无官方公告和 CVE 编号等尚未确认的信息，提醒读者区分已证实事实与待补全细节。

**标签**: `#供应链安全`, `#Linux/Debian`, `#后门`, `#root权限`, `#开源软件审计`

---

<a id="item-ai-creator-2"></a>
### [vLLM 发布 v0.36.0：新增多模型支持与 KV 缓存优化](https://github.com/vllm-project/vllm/releases/tag/v0.36.0) ⭐️ 7.0/10

vLLM 于 2026 年 12 月 25 日发布 v0.36.0，该版本包含来自 427 名贡献者（其中 107 名新贡献者）的 1,055 次提交。发布说明列出多项新增模型与多模态支持，包括 Qwen4 MoE（覆盖 NVIDIA、AMD ROCm 和 Intel XPU）、Molmo3 多模态、Cohere Transcribe 2.0 与 Sirocco-ASR-v1 等；推理侧新增 Hopper SM90 上的原生 FP8-KV 注意力（基于 FlashAttention 4）、全注意力层 NVFP4 KV cache 搭配滑动窗口层 FP8，以及 \`--attention-backend CAKE\` 等后端选项。发布说明还给出若干 NVIDIA 性能数据，例如 GLM-5.3-Flash 专用解码在 Hopper 上端到端吞吐提升 11.8–12.0%，但材料未提供完整基准条件与破坏性变更细节。

github · khluu · 12月25日 10:21

**「为何值得关注」** 这是 vLLM 的一次常规正式版本迭代，但发布说明同时覆盖新模型支持、注意力与 KV cache 后端、投机解码以及 ROCm/XPU 构建产物，对正在评估部署平台或升级推理框架的开发者有直接参考价值。材料未说明这些变化对现有部署的兼容性影响，也未给出与上一版本的完整对比。

**「内容切入角度」** 可做角度：从 v0.36.0 的发布说明出发，梳理“新增模型支持”与“KV cache/注意力后端变化”两条线，重点说明哪些能力绑定特定硬件（如 Hopper SM90 的 FP8-KV 注意力、ROCm 10.1 镜像），以及升级前需要核对的构建产物与依赖版本。

**标签**: `#vLLM`, `#推理引擎`, `#模型支持`, `#KV缓存优化`, `#开源发布`

---

<a id="item-ai-creator-3"></a>
### [ZeroTier 披露数据安全事件，建议用户重建网络](https://status.zerotier.com/posts/details/PEAUZTB) ⭐️ 7.0/10

ZeroTier 在官方状态页披露一起数据安全事件，称攻击者可能访问过其托管的控制器密钥；若密钥被利用，攻击者可修改用户网络配置，包括向网络添加未授权设备。公告同时表示无法确认密钥是否被访问，也没有证据表明已发生滥用，并建议用户重建 ZeroTier 网络、迁移所有设备。该建议对使用 ZeroTier 的开发者与团队有直接操作影响，但实际影响范围仍不确定。

hackernews · Lobsters · 12月25日 02:49 · [社区讨论](https://news.ycombinator.com/item?id=51045551)

**「为何值得关注」** 这是 ZeroTier 官方状态页发布的已确认安全公告，且给出了重建网络的具体操作建议；但公告本身强调密钥是否被访问、是否被滥用均未证实，因此目前能确认的是风险提示与应对建议，而非已发生的入侵后果。

**「内容切入角度」** 可做角度：从官方公告中“可能访问托管控制器密钥”与“无法确认是否被访问”的表述差异出发，梳理用户被建议重建网络、迁移设备的具体操作，并说明自托管控制器在架构上为何能减少对托管密钥的依赖。

**「社区讨论」** HN 评论中，多位用户借机推荐自托管 ZeroTier 控制器，认为控制器与 rendezvous 系统分离、客户端无需定制即可使用；也有用户指出免费套餐仅允许一个网络，重建意味着必须先删除现有网络，并希望官方放宽限制。另有评论认为“数据安全事件”的措辞淡化了潜在风险，但这一判断属于社区观点，官方仍表示未确认密钥被访问或滥用。

**标签**: `#ZeroTier`, `#数据安全事件`, `#网络控制器密钥`, `#自托管`, `#开发者基础设施`

---

<a id="item-ai-creator-4"></a>
### [特朗普称将签署限制中国获取美国 AI 芯片的法案](https://news.google.com/rss/articles/CBMiowFBVV95cUxPQkdtNUUyYWh0bU1EZFVZSm1zZ05wTzMwU1M2bkNSNjd4UmVfajg5UzhPN2Q4MHJNS1Y0Mld2ZTRJRkpDTDVtdjRTTm5mN2RGT0RlX3pWRk51UnJxanhVYTVBSTloTFpVTUNMeUg5UzJqMk5JVTRBSXd0U2k1Q25aQVg0eHdzQjBwSjdGaWgteld3UTZMb2lwb3JOek1lUXlieVZZ?oc=5) ⭐️ 7.0/10

据 Euronews.com 报道，特朗普表示将签署一项限制中国获取美国 AI 芯片的法案。相关报道标题还提到该法案涉及 AI 芯片与工具出口，并称中方警告将采取反制措施。目前材料仅有标题，未提供法案文本、签署日期、覆盖的芯片型号或实体范围，因此具体限制内容尚待确认。

google\_news · Euronews.com · 12月25日 15:56

**「为何值得关注」** 这是美国总统公开承诺签署出口限制立法的表态，若落地将影响 AI 硬件供应链与出口管制格局；但法案细节与生效时间尚未在材料中证实。

**「内容角度」** 可做角度：梳理“总统表态—法案文本—实际限制范围”之间的信息缺口，说明目前哪些内容已确认、哪些仍需等待法案细节。

**标签**: `#AI chips`, `#export controls`, `#US-China tech policy`, `#semiconductors`, `#regulation`

---