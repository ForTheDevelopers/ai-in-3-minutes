# 3分钟搞懂OpenAI

> ⭐入门 · 阅读时间 3分钟 · 更新于 2026-11-30
>
> OpenAI 从非营利实验室一路变成估值 1.25 万亿美元的公司，几乎每一次转型都是因为算力太贵、钱不够用。本文按关键转折讲清它的公司结构、收入和算力投入，以及它在用户数上领先、收入却被 Anthropic 反超的原因。

## 一句话定义

**OpenAI** = 2015 年在旧金山成立的 AI 公司，做出了 GPT 系列大模型和 ChatGPT，现在的主要产品是 ChatGPT、编程 Agent **Codex**，以及给开发者调用模型的 API。它最初是一家非营利研究机构，目标是研发对全人类有益的通用人工智能（AGI），后来为了筹到训练模型需要的钱，一步步改成了由非营利基金会控股的公益公司。

截止 2026 年 11 月，OpenAI 旗下产品的活跃用户已经超过 10 亿，ChatGPT 是全世界用户最多的 AI 产品；OpenAI 最近一轮融资的估值是 1.25 万亿美元，已经秘密递交了上市申请，但它到现在还没有盈利。

如果要用一句话概括 OpenAI 这十年，那就是：**几乎每一次大的转型，背后都是同一个原因，训练和运行模型需要的算力太贵，原来的方式筹不到足够的钱。**下面按时间顺序，看它在几个关键节点上做了什么选择。

![OpenAI 的六个关键转折：2015 年非营利实验室、2019 年上限盈利、2022 年 ChatGPT 上线、2023 年董事会风波、2025 年重组为公益公司、2026 年估值 1.25 万亿美元](images/08-timeline-turning-points-macaron.jpg)

## 2015 年：一家不以赚钱为目标的实验室

OpenAI 成立于 2015 年 12 月，联合创始人包括 **Sam Altman**、**Elon Musk**、**Greg Brockman**、**Ilya Sutskever** 等人。当时 Google 收购的 DeepMind 是 AI 研究的领头羊，创始团队担心最强的 AI 被一家大公司垄断，所以把 OpenAI 设成了非营利机构，研究成果尽量公开，这也是名字里“Open”的由来。

成立时宣布的资金承诺是 10 亿美元，但实际到账的钱要少得多，几年下来只有一亿多美元。马斯克到底投了多少钱，双方的说法也不一样：OpenAI 说他投入的不到 4500 万美元，马斯克一方的说法则更高。

2018 年 2 月，马斯克退出了董事会。他当时给出的理由是和特斯拉的 AI 业务有利益冲突；而按 OpenAI 后来公开的邮件，双方在要不要成立营利实体、由谁来控制公司这些问题上有分歧，马斯克还提出过把 OpenAI 并入特斯拉。这段旧账后来变成了一场官司，后面会讲到。

## 2019 年：钱不够，只好先成立一家营利公司

做出 GPT-2 之后，OpenAI 发现训练更大的模型需要的算力是以亿美元计的，靠捐款根本撑不住。

2019 年 3 月，它在非营利组织下面设立了一家**上限盈利**（Capped-Profit）公司：投资人可以拿到回报，但回报有上限，超出部分归非营利母体，而非营利董事会仍然控制整个公司。同年 7 月，微软投资了 10 亿美元，2023 年初又追加了约 100 亿美元，前后累计投入约 130 亿美元。作为交换，微软拿到了 OpenAI 模型的使用授权，Azure 也成了 OpenAI 的独家云服务商。

这笔钱支撑了 GPT-3（2020 年）和后来的 GPT-4。**但这个结构也埋下了一个隐患：管公司的是一个不对投资人负责的非营利董事会，而出钱的是微软和其他投资人。**这个矛盾在 2023 年爆发了。

## 2022 年：ChatGPT 本来只是一次“研究预览”

2022 年 11 月 30 日，OpenAI 上线了 ChatGPT。它用的是 GPT-3.5 模型，OpenAI 当时把它定位成一次收集用户反馈的研究预览，内部并没有预料到它会这么火：上线 5 天用户就超过了 100 万，按瑞银的估算，两个月后月活跃用户就达到了 1 亿，是当时增长最快的消费级应用。

![Sam Altman 2022 年 12 月 5 日发的推文：ChatGPT 周三上线，今天用户突破了 100 万](images/05-altman-chatgpt-1m-users.jpg)
*图注：Sam Altman 在 X 上发的推文，原文意思是“ChatGPT 周三上线，今天用户突破了 100 万！”。ChatGPT 是 2022 年 11 月 30 日（周三）上线的，这条推文发在 12 月 5 日，也就是上线后的第 5 天。*

ChatGPT 改变了 OpenAI 的性质。在这之前，它是一家主要和研究者、开发者打交道的模型公司；在这之后，它变成了一家要服务几亿普通用户的产品公司，要做 App、做会员、做客服，还要承担海量用户带来的推理成本。2023 年 2 月推出的 ChatGPT Plus 会员（每月 20 美元），是它第一个面向普通人的收费产品。

## 2023 年 11 月：董事会为什么没能罢免 CEO？

2023 年 11 月 17 日，OpenAI 董事会突然宣布罢免 Sam Altman，理由是他和董事会的沟通“不够坦诚”。同时被解除董事长职务的 Greg Brockman 随即辞职。

接下来的几天里：

```
11月17日：董事会罢免 Altman，Brockman 辞职
11月19日：微软宣布 Altman 和 Brockman 将加入微软，牵头新的 AI 团队
11月20日：公司大约 770 名员工里，有 700 多人签署公开信，
          要求董事会辞职、让 Altman 回来，否则就集体跳槽去微软
11月21日：双方达成协议，Altman 回归 CEO，董事会大换血
```

按照公司章程，非营利董事会确实有权罢免 CEO，但这次它最后没能做到，原因在于：员工手里有大量期权，公司如果散了，期权就会变得一文不值；微软投了 100 多亿美元，也不可能看着团队流失。**这件事说明，OpenAI 早期那套“非营利董事会控制一切”的结构，在公司规模变大、资本大量进入之后已经很难真正执行了。**

风波之后，原董事会成员大部分离开，前 Salesforce 联席 CEO Bret Taylor 出任董事长，Altman 在 2024 年 3 月重新回到了董事会。参与罢免的首席科学家 Ilya Sutskever 在 2024 年 5 月离职，创办了 Safe Superintelligence（SSI）。

## 2025 年：完成重组，非营利基金会仍然控股

ChatGPT 火了之后，OpenAI 需要的钱从几十亿美元变成了几千亿美元，上限盈利的结构让很多投资人不愿意出钱，也没办法上市。经过一年多和加州、特拉华州检察长的反复沟通，OpenAI 在 2025 年 10 月 28 日完成了重组：

- **OpenAI Foundation**（OpenAI 基金会）：原来的非营利母体，持有营利公司约 26% 的股份，当时价值约 1300 亿美元，并且有权任命营利公司的全部董事。基金会承诺先拿出 250 亿美元，用在医疗健康和应对 AI 风险上。
- **OpenAI Group PBC**：营利实体，变成了**公益公司**（PBC），也就是在法律上既要为股东赚钱，也要兼顾公开写明的使命。投资人的回报不再有上限。
- **微软**：持股约 27%，其余约 47% 由员工和其他投资人持有。

和微软的合作也一起改了，并且在 2026 年 4 月 27 日又调整了一次。到目前为止，主要变化有这几条：

- 微软不再是独家云服务商，OpenAI 的产品可以放到任何一家云平台上卖，但新产品原则上还是先在 Azure 上线；OpenAI 另外承诺采购约 2500 亿美元的 Azure 算力。
- 微软对 OpenAI 模型和技术的授权延续到 2032 年，但不再是独家授权。
- 原合同里有一条 **AGI 条款**：一旦 OpenAI 宣布做出了 AGI，微软的部分权利就会终止。这条在 2026 年 4 月被整个删掉了。
- OpenAI 给微软的收入分成持续到 2030 年，但设了总额上限；微软不再反过来给 OpenAI 分成。

**简单来说，微软从“独家合作伙伴”变成了“最大的股东之一”，OpenAI 则拿到了更多选择算力和销售渠道的自由。**

马斯克对这次转型的诉讼也有了结果。他在 2024 年起诉 OpenAI 背离了非营利的初衷，2026 年 4 月 27 日在加州奥克兰开庭，5 月 18 日陪审团一致裁定，马斯克起诉的时间已经超过了法律规定的期限，OpenAI、Altman 和 Brockman 不承担责任。马斯克表示会上诉。

## 用户最多，收入却被 Anthropic 反超了

截止 2026 年 2 月，OpenAI 公布的数据是：ChatGPT 每周有 9 亿活跃用户，付费的个人用户超过 5000 万，付费的企业用户超过 900 万。7 月底它又宣布，旗下产品的活跃用户合计超过了 10 亿，企业客户超过 200 万家。

但用户多，不等于收入多。按媒体披露的审计财报数据，OpenAI 2025 年的收入约为 131 亿美元，总成本却在 340 亿美元左右，经营亏损接近 210 亿美元。2026 年 3 月，OpenAI 官方说月收入已经超过 20 亿美元；按媒体报道，它 2026 年第一季度的收入是 57 亿美元，第二季度是 67 亿美元，两个季度都还是亏损的。

作为对比，Anthropic 在招股书里披露的 2026 年第二季度收入是 116 亿美元，并且单季经营利润已经转正。**OpenAI 的用户量是 Anthropic 的很多倍，季度收入反而只有对方的六成左右，原因在于两家的收入结构不一样：**

- **ChatGPT 的大部分用户是免费的**。每周 9 亿多用户里，付费的只有 5000 多万，比例大约是 6%。免费用户同样要消耗算力，这部分成本只能靠付费用户和融资来覆盖。
- **Anthropic 的大部分收入来自按用量计费**。企业和开发者调用模型写代码、跑 Agent，一个任务往往要来回调用模型几十次，用得越多付得越多，收入随着用量直接增长。

OpenAI 也在补这块短板。2026 年 2 月，它开始在美国的 ChatGPT 免费版和 Go 版里投放广告；同时把重心转向企业和编程，把 Codex 并进了 ChatGPT 桌面端，推出了能连续工作几个小时、直接交付文档和表格的 Work 模式。

## 钱主要花在了算力上

OpenAI 之所以一直亏损，最大的开销是算力。它在 2025 年签下了一连串规模空前的算力合同：

| 合作方 | 内容 |
|---|---|
| **星际之门**（Stargate） | 2025 年 1 月和软银、甲骨文一起宣布，计划在美国投资 5000 亿美元、建设 10 吉瓦的 AI 数据中心 |
| **甲骨文** | 5 年内采购超过 3000 亿美元的算力，对应新增约 4.5 吉瓦的数据中心容量 |
| **英伟达** | 2025 年 9 月签署意向协议，计划部署至少 10 吉瓦的英伟达系统，英伟达最多投资 1000 亿美元 |
| **AMD** | 部署 6 吉瓦的 AMD GPU，AMD 给了 OpenAI 认购约 10% 股份的权利 |
| **博通** | 合作开发 OpenAI 自研的 AI 芯片，规模 10 吉瓦，2026 年下半年开始部署 |
| **微软、亚马逊** | 采购约 2500 亿美元的 Azure 算力；和亚马逊 AWS 签了 7 年 380 亿美元的合同 |

这里的“吉瓦”说的是数据中心的用电功率，1 吉瓦大约相当于一台大型核电机组的发电功率。**这些合同加起来是上万亿美元的支出承诺，而 OpenAI 一年的收入目前只有几百亿美元，中间的差额只能靠不断融资来填补。**这也是外界质疑 AI 泡沫时，最常拿 OpenAI 举例的原因。

![星际之门在美国得克萨斯州阿比林的数据中心园区航拍，几栋大型机房周围还在施工](images/06-stargate-abilene.jpg)
*图注：OpenAI 官网发布的星际之门第一个园区，位于美国得克萨斯州阿比林。图中每一栋橙色屋顶的长方形建筑都是一座机房，右下角成排的设备是给机房散热用的冷却装置，远处还有大片正在施工的区域。这张图出自 OpenAI 2025 年 9 月公布新增 5 个站点的文章。*

![动画：机房不停地从油箱里抽油，油箱见底就换一只更大的再加满，砸出“微软 130亿”“1220亿”，最后整排机房还在抽](images/01-fuel-tank.gif)

所以 OpenAI 的融资规模也越来越大：

| 时间 | 融资 | 估值 |
|---|---|---|
| 2019–2023 年 | 微软累计投资约 130 亿美元 | — |
| 2024 年 10 月 | 66 亿美元 | 1570 亿美元 |
| 2025 年 3 月 | 400 亿美元，软银领投 | 3000 亿美元 |
| 2025 年 10 月 | 员工股份出售 | 5000 亿美元 |
| 2026 年 3 月 | 1220 亿美元，亚马逊、英伟达、软银等参与 | 8520 亿美元 |
| 2026 年 11 月 | 据报道已完成第一部分 110 亿美元 | 1.25 万亿美元 |

11 月这轮融资的数字来自媒体报道，OpenAI 还没有正式公布，而且估值比它最初希望的 1.4 万亿美元要低一些。

上市方面，OpenAI 在 2026 年 6 月 8 日宣布已经向美国证监会秘密递交了上市申请。Altman 在 9 月表示今年不会上市，11 月又在公开活动上说公司仍然计划上市。**截至目前，上市时间还没有确定**，而竞争对手 Anthropic 已经在 11 月 19 日登陆纳斯达克。

## 产品线越收越窄，集中到了 ChatGPT 和 Codex

2024 到 2025 年，OpenAI 的产品铺得很开：视频生成 Sora、AI 浏览器 ChatGPT Atlas、自定义助手 GPTs、开放权重模型 gpt-oss 等。但到了 2026 年，它开始明显收缩：

- **Sora 关停**：Sora 2 在 2025 年 9 月发布，同时推出了一个类似抖音的短视频 App。2026 年 3 月 24 日，OpenAI 宣布关闭 Sora，App 在 4 月 26 日停止服务，API 在 9 月 24 日下线。OpenAI 给出的解释是，需要在算力成本很高的产品上做取舍。
- **ChatGPT 和 Codex 合并**：2026 年 7 月推出的新版 ChatGPT 桌面端，把 Codex 合并了进去，里面有日常对话的 Chat、处理办公任务的 Work，以及写代码的 Codex 三块功能。
- **模型更新很快**：2026 年 9 月发布 GPT-6，11 月 17 日又发布了 GPT-6.2 Astra 和 Sol，先在 ChatGPT 的 Work、Codex 和 API 里提供。GPT 各个档位怎么选、价格多少，可以看文末相关阅读里的《3分钟搞懂GPT系列》。

![Sora 官方账号 2026 年 3 月 24 日在 X 上宣布告别 Sora App](images/07-sora-app-goodbye.jpg)
*图注：Sora 官方账号在 X 上发的告别帖，意思是“我们要和 Sora App 说再见了，感谢每一位用 Sora 创作、分享和建立社区的人”，并表示之后会公布 App 和 API 的停止时间。这条帖子最初写的是“告别 Sora”，大约一小时后改成了“告别 Sora App”，图中左下角显示的就是修改时间。*

**这说明 OpenAI 的重心已经从“什么都试一下”，转到了能直接带来收入的方向**，尤其是企业办公和编程，这也正是 Anthropic 赚钱最多的地方。

还有一个方向是硬件。2025 年 5 月，OpenAI 用约 65 亿美元收购了苹果前首席设计官 Jony Ive 参与创办的硬件公司 io，计划做一款全新的 AI 设备。按 OpenAI 高管在法庭文件里的说法，第一款设备最早也要到 2027 年 2 月之后才会发货。

## 创始团队还剩谁？

OpenAI 是 AI 行业里人才流出最多的公司之一，很多明星 AI 公司的创始人都来自这里：

- **Anthropic**：2021 年由 Dario Amodei 等 7 位 OpenAI 前员工创立，现在是 OpenAI 最主要的竞争对手。
- **Safe Superintelligence（SSI）**：前首席科学家 Ilya Sutskever 在 2024 年创办。
- **Thinking Machines Lab**：前 CTO Mira Murati 在 2024 年离职后创办。

11 位联合创始人里，截至目前还留在公司的主要是 CEO Sam Altman 和总裁 Greg Brockman。Brockman 在 2026 年的权力明显变大：负责应用业务的 Fidji Simo 4 月因病休假，7 月宣布退出全职岗位，Brockman 接手了 ChatGPT 产品、销售、企业业务和算力。现在的首席科学家是 2024 年接替 Ilya 的 Jakub Pachocki。

OpenAI 和美国政府的关系也越来越近。2026 年 2 月底，Anthropic 因为拒绝放宽军事用途限制被美国国防部排除在外，OpenAI 当天就和国防部达成协议，在机密网络上部署自己的模型，并在合同里写明不能用于大规模监控美国民众和自主武器。这件事在 OpenAI 内部和外界都引起了不少争议。

## OpenAI 和主要对手有什么不同？

| 对比项 | OpenAI | Anthropic | Google |
|---|---|---|---|
| 主力产品 | ChatGPT、Codex | Claude、Claude Code | Gemini，以及搜索、安卓里的 AI 功能 |
| 最大优势 | 用户最多，ChatGPT 几乎是 AI 的代名词 | 企业和编程场景，收入增长最快 | 自研 TPU 芯片、搜索和安卓的用户入口 |
| 主要收入 | 个人订阅占比较高，正在往企业和广告扩展 | 企业和开发者按用量付费，约占八成 | 云服务、搜索广告、订阅 |
| 算力来源 | 主要租用和合作建设，自研芯片还在路上 | 同时用亚马逊、谷歌、微软的算力 | 主要用自己的 TPU |
| 是否盈利 | 还在亏损 | 2026 年二季度经营利润转正 | 母公司整体盈利 |
| 上市进度 | 已秘密递交申请，时间未定 | 2026 年 11 月在纳斯达克上市 | 已上市 |

从这张表可以看出，OpenAI 最大的优势是用户规模和品牌，最大的短板是没有自己的芯片和现成的赚钱业务，只能靠融资撑起巨额的算力投入。**它接下来要证明的，是能不能把 10 亿用户转化成足够覆盖成本的收入。**

## 国内能用吗？

OpenAI 的服务不对中国内地开放，ChatGPT 和 API 都无法直接注册使用。国内用户如果想要类似的能力，豆包、DeepSeek、千问、元宝、Kimi、智谱等产品，日常写作、编程、问答基本都能覆盖。而且国产模型的 API 大多兼容 OpenAI 的接口格式，按 OpenAI 写的代码，一般改一下接口地址、API Key 和模型名就能切换过去。

## 时效性提醒

OpenAI 是变化最快的 AI 公司之一，下面这些内容最容易过时：

- **融资和上市**：11 月这轮融资还没有全部完成，最终金额和估值以公司公告为准；上市时间也还没有确定
- **收入和用户数**：OpenAI 不定期公布数据，很多数字来自媒体报道，以后续正式披露的财务数据为准
- **模型和产品**：GPT 基本一两个月更新一次，ChatGPT 的 Chat 和 Work 也正在合并成一个界面
- **管理层和诉讼**：2026 年高管变动频繁，马斯克的上诉也还没有结果

**建议**：访问官网查看最新信息

- OpenAI 官网：https://openai.com
- ChatGPT：https://chatgpt.com
- API 文档：https://platform.openai.com/docs

💬 **互动话题**：ChatGPT 的用户比 Claude 多得多，收入却被 Anthropic 反超了，你觉得 OpenAI 靠广告和企业业务能追回来吗？

📖 **相关阅读**：

- [3分钟搞懂GPT系列](../../03-models/01-gpt/README.md) - GPT 四个档位怎么选、ChatGPT 套餐和 API 价格
- [3分钟搞懂Anthropic](../02-anthropic/README.md) - 由 OpenAI 前员工创立的最主要竞争对手
- [3分钟搞懂Codex](../../07-dev-tools/07-codex/README.md) - OpenAI 的编程 Agent
- [3分钟搞懂微软AI](../05-microsoft-ai/README.md) - OpenAI 最大的股东之一
- [3分钟搞懂xAI](../06-xai/README.md) - 马斯克离开 OpenAI 后创办的 AI 公司
- [3分钟搞懂中国AI公司版图](../10-china-ai-landscape/README.md) - 国内能用的同类模型和公司

**资料来源**：

- OpenAI，Built to benefit everyone（2025-10-28，重组和股权结构）：https://openai.com/index/built-to-benefit-everyone/
- OpenAI，Our structure：https://openai.com/our-structure/
- TechCrunch，OpenAI completes its for-profit recapitalization（2025-10-28）：https://techcrunch.com/2025/10/28/openai-completes-its-for-profit-recapitalization/
- NBC News，A nonprofit on top, billions below: Inside OpenAI's new corporate balancing act：https://www.nbcnews.com/tech/tech-news/openai-restructuring-company-structure-chatgpt-invest-own-rcna240138
- Microsoft，The next phase of the Microsoft-OpenAI partnership（2026-04-27）：https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/
- CNBC，OpenAI shakes up partnership with Microsoft, capping revenue share payments（2026-04-27）：https://www.cnbc.com/2026/04/27/openai-microsoft-partnership-revenue-cap.html
- OpenAI，Accelerating the next phase of AI（2026-03，1220 亿美元融资）：https://openai.com/index/accelerating-the-next-phase-ai/
- Bloomberg，OpenAI Completes $11 Billion Portion of Funding at $1.25 Trillion Value（2026-11-06）：https://www.bloomberg.com/news/articles/2026-11-06/openai-completes-11-billion-portion-of-funding-at-1-25-trillion-value
- CNBC，OpenAI confidentially files for IPO（2026-06-08）：https://www.cnbc.com/2026/06/08/openai-confidentially-files-for-ipo-prepping-wall-street-for-ai-debut.html
- Yahoo Finance，OpenAI CEO Sam Altman on potential IPO: 'We plan to be public'（2026-11-18）：https://finance.yahoo.com/markets/article/openai-ceo-sam-altman-on-potential-ipo-we-plan-to-be-public-184333485.html
- TechCrunch，ChatGPT reaches 900M weekly active users（2026-02-27）：https://techcrunch.com/2026/02/27/chatgpt-reaches-900m-weekly-active-users
- Bloomberg Law，OpenAI Has More Than 1 Billion Users, 2 Million Businesses（2026-07-31）：https://news.bloomberglaw.com/artificial-intelligence/openai-has-more-than-1-billion-users-2-million-businesses
- TechSpot，OpenAI made $13 billion in 2025, lost $21 billion：https://techspot.com/news/112794-openai-made-13-billion-2025-lost-21-billion.html
- The Next Web，OpenAI spent $34bn last year as it lines up for an IPO：https://thenextweb.com/news/openai-spent-34bn-last-year-as-it-lines-up-for-an-ipo
- Wall Street Journal 关于 OpenAI 2026 年第一、二季度收入的报道（经 Safeguard 汇总）：https://safeguard.sh/resources/blog/openai-revenue-losses-and-cash-burn-what-has-been-reported
- Anthropic, PBC，Form S-1 招股书（2026 年第二季度收入和经营利润）：https://www.sec.gov/Archives/edgar/data/0002130357/000162828026067168/anthropicpbc-sx1.htm
- Al Jazeera，Anthropic starts trading in the US after blockbuster IPO（2026-11-19）：https://www.aljazeera.com/economy/2026/11/19/anthropic-starts-trading-in-the-us-after-blockbuster-ipo
- TechCrunch，ChatGPT rolls out ads（2026-02-09）：https://techcrunch.com/2026/02/09/chatgpt-rolls-out-ads/
- OpenAI，OpenAI, Oracle, and SoftBank expand Stargate with five new AI data center sites：https://openai.com/index/five-new-stargate-sites/
- Fierce Network，Encyclopedia of AI deals（英伟达、AMD、博通协议）：https://www.fierce-network.com/cloud/fierce-networks-encyclopedia-ai-deals
- Al Jazeera，Elon Musk loses US lawsuit against OpenAI（2026-05-18）：https://www.aljazeera.com/news/2026/5/18/elon-musk-loses-lawsuit-against-openai
- NBC News，Elon Musk loses OpenAI trial against Sam Altman：https://www.nbcnews.com/tech/tech-news/openai-elon-musk-case-verdict-rcna345655
- TechCrunch，OpenAI says Musk only ever contributed $45 million（2024-03-05）：https://techcrunch.com/2024/03/05/openai-response-elon-musk-lawsuit/
- OpenAI，OpenAI and Elon Musk（2024-03-05）：https://openai.com/index/openai-elon-musk/
- NPR，ChatGPT-maker OpenAI fires CEO Sam Altman for lack of candor with company（2023-11-17）：https://www.npr.org/2023/11/17/1213892587/chatgpt-open-ai-ceo-sam-altman-ousted
- NBC News，Sam Altman joins Microsoft after OpenAI ouster：https://www.nbcnews.com/business/business-news/sam-altman-joins-microsoft-openai-ouster-rcna125940
- MacRumors，OpenAI Discontinuing Sora AI Video App（2026-03-24）：https://macrumors.com/2026/03/24/openai-discontinuing-sora-ai-video-app/
- The Decoder，OpenAI sets two-stage Sora shutdown：https://the-decoder.com/openai-sets-two-stage-sora-shutdown-with-app-closing-april-2026-and-api-following-in-september/
- OpenAI，Introducing GPT-6.2 Astra and Sol（2026-11-17）：https://openai.com/index/introducing-gpt-6-2-astra-sol/
- 9to5Mac，OpenAI upgrades ChatGPT and Codex with new GPT-6.2 Astra and Sol models（2026-11-17）：https://9to5mac.com/2026/11/17/openai-upgrades-chatgpt-and-codex-with-new-gpt-6-2-astra-and-sol-models/
- OpenAI Help Center，Moving to the new ChatGPT desktop app：https://help.openai.com/en/articles/20001276-moving-to-the-new-chatgpt-desktop-app
- T3，Sir Jony Ive's OpenAI device gets a tentative release date：https://www.t3.com/tech/sir-jony-ives-openai-device-gets-a-tentative-release-date-although-we-still-dont-yet-know-what-it-is
- Axios，OpenAI reshuffles as top execs step back for health reasons（2026-04-03）：https://www.axios.com/2026/04/03/openai-fidji-simo-medical-leave-reshuffle
- CNBC，OpenAI power consolidates under co-founder Greg Brockman ahead of prospective IPO（2026-07-10）：https://www.cnbc.com/2026/07/10/openai-power-consolidates-under-co-founder-greg-brockman-ahead-of-ipo.html
- Bloomberg，OpenAI Reaches Agreement With Pentagon to Deploy AI Models（2026-02-28）：https://www.bloomberg.com/news/articles/2026-02-28/openai-reaches-agreement-with-pentagon-to-deploy-ai-models
- Wikipedia，OpenAI：https://en.wikipedia.org/wiki/OpenAI
- Sam Altman 在 X 上的推文（2022-12-05，文中 ChatGPT 破百万用户截图出处）：https://x.com/sama/status/1599668808285028353
- OpenAI，OpenAI, Oracle, and SoftBank expand Stargate with five new AI data center sites（文中阿比林园区航拍图出处）：https://openai.com/index/five-new-stargate-sites/
- Sora 官方账号在 X 上的告别帖（2026-03-24，文中截图出处）：https://x.com/soraofficialapp/status/2036546752535470382

---

[📚 返回目录](../README.md) ｜ 下一篇：[3分钟搞懂Anthropic](../02-anthropic/README.md) ➡️
