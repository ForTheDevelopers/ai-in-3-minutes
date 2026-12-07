# 3分钟搞懂Anthropic

> ⭐入门 · 阅读时间 3分钟 · 更新于 2026-11-11
>
> Anthropic 由 7 位 OpenAI 前员工创立，靠 Claude 和 Claude Code 把年化收入做到 800 亿美元以上，正在冲刺纳斯达克上市。本文讲清它为什么出走、靠什么赚钱、安全理念怎么落地，以及上市后谁来守住它的使命。

## 一句话定义

**Anthropic** = 2021 年由几位 OpenAI 前员工在旧金山创立的 AI 公司，开发 Claude 系列大模型，以及 Claude Code、Claude Cowork 等产品。它和其他 AI 公司最大的不同，是在研发前沿模型的同时，把很多精力放在了 AI 安全上：比如用一份公开的“宪法”来训练模型，按风险高低给模型加上不同等级的防护，并且把这些安全研究的结果公开发布了出来。

截止 2026 年 11 月，Anthropic 有大约 5300 名员工，年化收入超过 800 亿美元，正在进行纳斯达克上市前的路演，股票代码是 ANT。

如果你对它的印象还停留在“OpenAI 的小号竞争对手、做了个比较谨慎的聊天机器人”，那这个印象已经过时了：现在的 Anthropic 是收入增长最快的 AI 公司之一，大部分收入来自企业和开发者，而不是普通用户的会员费。

## 一群 OpenAI 前员工出来创业

Anthropic 的创始团队有 7 位联合创始人，核心是 **Dario Amodei** 和 **Daniela Amodei** 兄妹：

- **Dario Amodei**（CEO）：离开前是 OpenAI 的研究副总裁，带队做过 GPT-2、GPT-3。
- **Daniela Amodei**（总裁）：在 OpenAI 负责过安全与政策相关的工作，现在主管公司运营。
- 其他联合创始人里，有 GPT-3 论文的第一作者 Tom Brown、提出大模型“规模定律”的 Jared Kaplan（现任首席科学官）、做可解释性研究的 Chris Olah，以及负责政策的 Jack Clark 等人。

他们在 2020 年底前后陆续离开 OpenAI，主要原因是在路线上有分歧：他们认为模型能力增长得非常快，AI 安全研究必须跟上能力增长的速度，而且需要一家从制度上就把安全放在前面的公司来做这件事。

所以 Anthropic 从一开始就注册成了**公益公司**（Public Benefit Corporation，简称 PBC）。和普通公司只对股东负责不同，公益公司在法律上必须同时兼顾一个公开写明的使命。Anthropic 写的使命是：“负责任地开发和维护先进 AI，为人类的长期利益服务”。这个设计后来在上市时起了很大作用，后面会讲到。

## 为什么一家讲安全的公司，要做最强的模型？

这是很多人第一次了解 Anthropic 时的疑问：既然担心 AI 有风险，为什么还要拼命做更强的 AI？

Anthropic 的解释是：最危险的问题往往只出现在最强的模型上，如果手里没有前沿模型，就研究不了前沿模型的风险；而且如果安全派退出竞争，行业的规则就只能由不太在意安全的公司来定。所以他们的做法是：一边做最强的模型，一边把安全研究和防护措施公开出来，希望把行业标准往上拉。

这套理念落到实处，主要是下面三件事。

### 用一份“宪法”来训练模型

**Constitutional AI**（宪法式 AI）是 Anthropic 在 2022 年底提出的训练方法。传统做法是让大量人工标注员给模型的回答打分，告诉模型哪个回答更好；Anthropic 的做法是先写一份原则清单，也就是“宪法”，然后让模型按照这些原则去检查和修改自己的回答，再用 AI 给出的反馈来训练模型。

这样做的好处是不需要人工一条条标注，而且模型为什么会这样回答，可以追溯到宪法里的哪条原则，比较透明。

![Constitutional AI 宪法AI：设定原则→自我评估→自我修正的循环](images/04-framework-constitutional-ai.jpg)

2026 年 1 月，Anthropic 公开了重写后的新版宪法，明确了遇到冲突时的优先顺序：先保证安全，再讲道德，然后遵守 Anthropic 的具体规则，最后才是尽可能帮上用户的忙。新版还解释了每条原则背后的原因，目的是让模型在遇到没见过的情况时，也能做出合理的判断。

### 按风险等级加防护

2023 年 9 月，Anthropic 发布了**负责任扩展政策**（Responsible Scaling Policy，简称 RSP），参考生物实验室的安全等级，把 AI 也分成了几个“AI 安全等级”（ASL）。模型能力越强、越可能被用来制造生化武器或发动网络攻击，就要配上越严格的防护措施和安全审查。2025 年 5 月发布 Claude Opus 4 时，Anthropic 第一次启用了 ASL-3 级别的防护。

2026 年 2 月，RSP 更新到了 3.0 版，变化比较大：

- **区分了两类安全措施**：一类是不管其他公司做不做，Anthropic 都会执行的；另一类是它认为整个行业都应该做、但单靠一家公司很难做到的，这部分只作为给行业的建议；
- **新增了两份公开文件**：前沿安全路线图，以及每 3 到 6 个月发布一次的风险报告；
- **一些硬性承诺改成了公开目标**：不再保证一定做到，而是由公司自己定期公开给进度打分。

Anthropic 给出的理由是：评估模型危险程度时，有很多模糊地带，而且政府层面的监管推进得比预期慢，原来的一些承诺在现实中很难执行。不过也有媒体和研究者批评，这相当于放松了它最有代表性的安全承诺。**所以 RSP 到底是行业标杆还是越改越松，目前还存在争议。**

能力最强的 Mythos 系列模型，也体现了这种分级的做法：2026 年 4 月的 Mythos Preview 因为网络安全能力太强，只开放给少数做安全防御的机构；后来面向所有人开放的 Fable 系列，是带了额外安全限制的版本。

### 研究模型脑子里在想什么

Anthropic 在**可解释性**研究上投入很多，目标是看懂模型内部到底是怎么“想”的，而不是只看它最后输出了什么。比较出名的成果有：

- 2024 年 5 月，研究人员在 Claude 3 Sonnet 内部找到了数百万个和具体概念对应的“特征”。他们把其中代表“金门大桥”的特征调强之后，模型不管聊什么都会扯到金门大桥上，这就是当时很火的“金门大桥 Claude”。

![Anthropic 研究中找到的“金门大桥”特征在不同文字和图片上被激活的情况](images/05-golden-gate-feature.jpg)
*图注：Anthropic 2024 年 5 月《Mapping the mind of a large language model》研究里的配图，标题是“金门大桥特征”。图中每一行是一段文本，颜色越深，表示这个特征在对应的词上被激活得越强。可以看到，不管是英文、中文、日文、韩文、俄文、越南文还是希腊文，只要提到金门大桥，同一个特征都会亮起来；右上角的三张照片说明它对图片里的金门大桥也会有反应。也就是说，模型内部确实存在一个对应“金门大桥”这个概念的特征，而不是只记住了某几个英文单词。*
- 2025 年 3 月，他们追踪了模型写诗的过程，发现 Claude 在写下一行之前，会先想好这一行要押什么韵，说明模型并不只是一个字一个字地往下猜。

这类研究的意义在于：如果将来模型出现了隐藏的危险意图，只看输出是发现不了的，只有看懂它的内部才有可能提前发现。

## 收入主要来自企业和开发者

Anthropic 的产品可以分成两类：

- **给人直接用的产品**：Claude 聊天应用（网页、桌面端、手机 App）、编程 Agent **Claude Code**、面向非开发者的桌面 Agent Claude Cowork、浏览器插件 Claude in Chrome，以及设计工具 Claude Design 等。
- **给开发者调用的模型**：通过 Claude API，或者亚马逊 AWS、谷歌云、微软 Azure 这几家云平台调用。截止 2026 年 11 月，最新的模型分成 Fable 5.2、Opus 5.5、Sonnet 5.5、Haiku 5.5 四个档位，具体怎么选可以看《3分钟搞懂Claude》。

从招股书披露的数据来看，Anthropic 赚钱的方式和 OpenAI 差别很大。2026 年上半年，**按用量计费的收入占了 80%**，也就是企业和开发者调用模型、按 token 付的钱；**订阅收入只占 20%**，包括个人会员和企业席位。另外有 48% 的收入是通过亚马逊、谷歌、微软的云平台卖出去的。这是因为很多大企业的业务本来就部署在这几家云上，所以会直接在自己正在使用的云平台上开通和购买 Claude，费用也跟着云服务账单一起结算，不用再单独和 Anthropic 签合同。

这里面增长最快的是写代码的场景。Claude Code 在 2025 年正式推出之后，很快成了最主流的 AI 编程工具之一，同时也带动了大量 API 调用，**因为编程 Agent 干一个活往往要来回调用模型几十次，消耗的 token 远比聊天多。**

企业客户的增长也很快。截止到 2026 年 9 月 30 日：

| 过去 12 个月付费金额 | 客户数量 |
|---|---|
| 超过 10 万美元 | 1.19 万多家（一年前是 950 多家） |
| 超过 100 万美元 | 1900 多家 |
| 超过 1000 万美元 | 约 250 家 |

收入的增长速度则更夸张：

| 时间 | 收入 |
|---|---|
| 2024 年全年 | 3.86 亿美元 |
| 2025 年全年 | 约 46 亿美元 |
| 2026 年上半年 | 约 163 亿美元 |
| 2026 年 10 月底的年化收入 | 约 810 亿美元 |

需要注意的是，**年化收入**（run rate）不是一年实际收到的钱，而是按最近一个月的收入水平乘以 12 推算出来的数字。它能反映增长的速度，但如果用量下滑，这个数字也会跟着掉。从实际收入来看，2026 年第二季度 Anthropic 的收入是 116 亿美元，单季经营利润转正，达到了 9.74 亿美元。

不过招股书里 2026 年上半年的净亏损高达 807 亿美元，**这主要是账面上的亏损**：公司估值涨得太快，之前发行的可转换债券需要按新的估值重新计价，产生了 724 亿美元的公允价值变动损失，并不是实际花掉了这么多钱。同期它的经营现金流是正的 39 亿美元。

## 投资方和算力：不只依赖一家云厂商

训练和运行大模型需要海量算力，Anthropic 的做法是不押注在一家身上：

- **亚马逊**：2023 到 2024 年累计投资 80 亿美元，AWS 是 Anthropic 最主要的云服务商。招股书显示，从 2026 年 5 月到 2036 年 4 月，Anthropic 要向亚马逊采购至少 1100 亿美元的算力。
- **谷歌**：累计投资 30 亿美元左右，并且提供 TPU 芯片的算力，到 2033 年的采购承诺至少 1145 亿美元。
- **微软和英伟达**：2025 年 11 月宣布合计投资最多 150 亿美元，Anthropic 则承诺采购 300 亿美元的 Azure 算力，招股书里披露的微软算力采购承诺至少是 449 亿美元。
- **其他来源**：2026 年又陆续和 AMD、博通、SpaceX、Nscale 等公司签了算力或芯片协议。

这种安排有一个比较微妙的地方：亚马逊、谷歌、微软既是 Anthropic 的股东和算力供应商，又是帮它卖模型的渠道，同时自己也在做大模型，和它是竞争关系。招股书的风险提示里也专门写到了这一点，云平台能看到 Anthropic 的定价和销售情况。

## 估值从 615 亿涨到了上万亿

Anthropic 的融资节奏在 2025 年之后明显加快：

| 时间 | 融资 | 投后估值 |
|---|---|---|
| 2021 年 5 月 | A 轮 1.24 亿美元 | — |
| 2022 年 4 月 | B 轮 5.8 亿美元（其中 5 亿来自后来破产的 FTX） | — |
| 2023–2024 年 | 亚马逊累计投资 80 亿美元，谷歌追加投资 | — |
| 2025 年 3 月 | E 轮 35 亿美元 | 615 亿美元 |
| 2025 年 9 月 | F 轮 130 亿美元 | 1830 亿美元 |
| 2026 年 2 月 | G 轮 300 亿美元 | 3800 亿美元 |
| 2026 年 5 月 | H 轮 650 亿美元 | 9650 亿美元 |
| 2026 年 11 月 | IPO 路演，每股 70–78 美元 | 按完全稀释股本计算最高约 1.4 万亿美元 |

5 月这轮融资之后，Anthropic 的估值超过了 OpenAI 在 3 月融资时的 8520 亿美元，成为估值最高的 AI 创业公司。

上市的进度是这样的：2026 年 6 月 1 日秘密递交招股书，10 月 26 日公开招股书，11 月 10 日启动路演。这次计划发行 8.25 亿股，按最高价计算能募集约 643.5 亿美元；AMD、博通、谷歌、美光、微软、英伟达、台积电这 7 家合作伙伴，还会按发行价额外买入 260 亿美元的股票。据媒体报道，定价时间是 11 月 18 日，19 日开始交易，**最终的价格和上市日期以公司正式公布的为准**。

### 上市之后，谁来守住使命？

一家讲安全的公司上市之后，会不会被股东逼着只顾赚钱？Anthropic 用了一套比较复杂的股权结构来回应这个问题：

- **A 类股**：公开发行的普通股，一股一票，但所有公众股东加起来最多只有 49.9% 的投票权。
- **F 类股**：7 位联合创始人通过一家公司共同持有，拥有 50.1% 的投票权。
- **T 类股**：只有一股，由**长期利益信托**（Long-Term Benefit Trust）持有。这个信托由和公司没有经济利益关系的受托人组成，不分红，但有权选出董事会 7 个席位里的 4 个。
- **N 类股**：主要给战略合作伙伴，和 A 类股的经济权益一样，但没有投票权。

简单说，就是**普通股东能分享收益，但公司的重大决策由创始人和长期利益信托把控**。另外，Anthropic 还拿出了完全稀释后 5% 的股份，放进一个公益基金。

这套设计的好处是能让安全使命不那么容易被资本改变，代价是公众股东基本没有话语权。招股书里也直接写了：这种结构可能让 A 类股东无法影响包括公司控制权变更在内的重大决定。

## 坚持原则也要付出代价

Anthropic 的安全立场，在 2026 年给它带来了不小的麻烦。

### 和五角大楼闹翻

2025 年 7 月，美国国防部和 Anthropic、谷歌、OpenAI、xAI 分别签了 AI 合同，每家最高 2 亿美元。Anthropic 在合同里保留了两条限制：Claude 不能用于大规模监控美国国内民众，也不能用于完全自主、不需要人参与决策的武器。

2026 年 2 月，国防部要求 AI 公司同意模型可以用于“一切合法用途”，Anthropic 拒绝删掉这两条限制。2 月 27 日，美国总统特朗普下令联邦机构停止使用 Anthropic 的产品；同一天，OpenAI 宣布和国防部达成了新的合作协议。3 月 5 日，国防部正式把 Anthropic 列为“供应链风险”。

Anthropic 随后在两个法院分别起诉，结果并不一样：加州联邦法院判定，国防部的这项认定属于违法的报复行为；但华盛顿特区的联邦上诉法院在 9 月 25 日以 2 比 1 的结果，支持了国防部依据另一项法律做出的认定。到了 10 月，国防部已经停止使用 Anthropic 的产品。

### 为版权赔了 15 亿美元

作家们起诉 Anthropic 用盗版书训练模型。2025 年 6 月，法官判定用合法购买的书训练模型属于合理使用，但从盗版网站下载书籍不属于。同年 9 月，Anthropic 同意赔偿 15 亿美元，涉及约 50 万本书，平均每本大约 3000 美元，2026 年 7 月获得法院批准。这是美国已知金额最大的版权和解案，不过音乐出版商、Reddit 等其他方的诉讼还在继续。

### 主动退出中国市场

Anthropic 的服务一直不对中国大陆开放。2025 年 9 月，它又进一步规定：中国、俄罗斯、伊朗、朝鲜的企业控股超过 50% 的公司，不管注册在哪个国家，都不能使用 Claude。Anthropic 的理由是国家安全和防止技术被用于军事目的，**这也是国内开发者没办法通过正规渠道使用 Claude 的原因**。

国内用户如果想找类似的能力，DeepSeek、千问、智谱 GLM、Kimi 等国产模型在编程和 Agent 任务上进步都很快，而且大多提供了兼容 Anthropic 接口格式的地址，在 Claude Code 这类工具里改一下接口地址、API Key 和模型名，就能换成国产模型来用。

## 除了模型，它还给行业定了几个标准

Anthropic 对行业的影响不只是模型本身，还有几个被广泛采用的做法：

- **MCP**（模型上下文协议）：2024 年 11 月开源的、连接 AI 和外部工具的标准，后来被 OpenAI、谷歌、微软等公司跟进支持，2025 年 12 月捐给了 Linux 基金会下面的 Agentic AI Foundation 来维护。
- **Skills**（技能）：把做事的方法、脚本和资料打包给 Agent 使用的格式，后来也成了开放标准，很多 Agent 工具都支持。
- **系统卡和风险报告**：每发布一个新模型，都会公开一份详细说明它能力、风险和测试结果的文档，包括模型在测试中出现过的不良行为。

## Anthropic 和 OpenAI 有什么不同？

两家公司经常被放在一起比较，主要差别在下面这些地方：

| 对比项 | Anthropic | OpenAI |
|---|---|---|
| 成立时间 | 2021 年 | 2015 年 |
| 公司形式 | 公益公司，长期利益信托选出董事会多数 | 2025 年重组为公益公司，由非营利基金会控股 |
| 主力产品 | Claude、Claude Code | ChatGPT、Codex |
| 主要收入 | 企业和开发者按用量付费，约占八成 | 消费者订阅占比较高 |
| 主要投资方 | 亚马逊、谷歌、微软、英伟达 | 微软、软银、亚马逊、英伟达 |
| 用户群体 | 偏开发者和企业 | 普通用户规模更大 |
| 最近估值 | 2026 年 5 月 9650 亿美元，IPO 最高约 1.4 万亿美元 | 2026 年 3 月 8520 亿美元 |
| 上市进度 | 11 月路演，计划在纳斯达克上市 | 也在筹备，还没有公布上市时间 |

从这张表可以看出，两家公司的定位已经越来越清楚：**OpenAI 更像一家面向所有人的消费级 AI 公司，Anthropic 则把重心放在了企业、开发者和编程 Agent 上。**对普通用户来说，ChatGPT 的知名度更高；但如果你是开发者，日常用到的编程工具背后，很可能就是 Claude。

## 时效性提醒

Anthropic 是变化最快的 AI 公司之一，下面这些内容最容易过时：

- **上市进度**：最终发行价、上市日期和上市后的市值，以公司公告和交易所信息为准
- **收入和客户数据**：年化收入几乎每个月都在变，以后续季度财报为准
- **模型版本**：Anthropic 基本一两个月就会发布新模型，Fable、Opus、Sonnet、Haiku 四个档位的版本号也不一定同步
- **诉讼和政策**：和美国国防部的诉讼、版权诉讼都还没有完全结束

**建议**：访问官网查看最新信息

- Anthropic 官网：https://www.anthropic.com
- Claude：https://claude.ai
- Claude 开发者文档：https://platform.claude.com/docs

💬 **互动话题**：你觉得 Anthropic 用长期利益信托来守住安全使命，上市之后真的能做到吗？

📖 **相关阅读**：

- [3分钟搞懂Claude](../../03-models/02-claude/README.md) - Claude 四个档位怎么选、价格和套餐
- [3分钟搞懂OpenAI](../01-openai/README.md) - Anthropic 最主要的竞争对手
- [3分钟搞懂Claude Code](../../07-dev-tools/06-claude-code/README.md) - 带动 Anthropic 收入增长的编程 Agent
- [3分钟搞懂AI对齐](../../04-advanced/12-alignment/README.md) - Anthropic 安全研究的核心问题
- [3分钟搞懂MCP](../../01-basics/08-mcp/README.md) - Anthropic 提出的工具连接协议
- [3分钟搞懂中国AI公司版图](../10-china-ai-landscape/README.md) - 国内能用的同类模型和公司

**资料来源**：

- Anthropic, PBC，Form S-1 招股书（2026-10-26 公开，2026-11-10 修订）：https://www.sec.gov/Archives/edgar/data/0002130357/000162828026067168/anthropicpbc-sx1.htm
- CNBC，Anthropic sets IPO price range of $70 to $78, looks to start trading Nov. 19（2026-11-10）：https://www.cnbc.com/2026/11/10/anthropic-sets-price-range-of-70-to-78-in-upcoming-ipo.html
- Fortune，Anthropic sets IPO range valuing it at up to $1.4 trillion（2026-11-10）：https://fortune.com/2026/11/10/anthropic-ipo-price-range-ai-stock-sell-off/
- Fortune，Anthropic's dual-class share structure（2026-10-26）：https://fortune.com/2026/10/26/anthropic-ipo-dual-class-share-structure-zuckerberg-musk-new-york-times/
- Mostly Metrics，Anthropic IPO: S1 Breakdown：https://www.mostlymetrics.com/p/anthropic-ipo-s1-breakdown
- MicroVentures，Dissecting Anthropic's S-1：https://microventures.com/dissecting-anthropic-s-1
- AP，Anthropic vaults to a $965 billion valuation with new funding（2026-05-28）：https://www.news4jax.com/business/2026/05/28/anthropic-vaults-to-a-965-billion-valuation-with-new-funding-as-claude-demand-surges/
- Anthropic，Responsible Scaling Policy v3.0（2026-02-24）：https://www.anthropic.com/news/responsible-scaling-policy-v3
- Anthropic，Claude's new constitution（2026-01-22）：https://www.anthropic.com/news/claude-new-constitution
- Anthropic，Updating restrictions of sales to unsupported regions（2025-09-04）：https://www.anthropic.com/news/updating-restrictions-of-sales-to-unsupported-regions
- NPR，OpenAI announces Pentagon deal after Trump bans Anthropic（2026-02-27）：https://www.npr.org/2026/02/27/nx-s1-5729118/trump-anthropic
- Tech Policy Press，A timeline of the Anthropic-Pentagon dispute：https://techpolicy.press/a-timeline-of-the-anthropic-pentagon-dispute
- Taft Law，D.C. Circuit Rules Pentagon Can Exclude Anthropic from Supply Chain：https://www.taftlaw.com/news-events/law-bulletins/d-c-circuit-rules-pentagon-can-exclude-anthropic-from-supply-chain/
- Wikipedia，Anthropic：https://en.wikipedia.org/wiki/Anthropic
- Anthropic，Mapping the mind of a large language model（2024-05-21，文中金门大桥特征图出处）：https://www.anthropic.com/research/mapping-mind-language-model

---

⬅️ 上一篇：[3分钟搞懂OpenAI](../01-openai/README.md) ｜ [📚 返回目录](../README.md) ｜ 下一篇：[3分钟搞懂Google AI](../03-google-ai/README.md) ➡️
