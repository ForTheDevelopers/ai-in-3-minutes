# 3分钟搞懂Meta AI

> ⭐⭐中级 · 阅读时间 3分钟 · 更新于 2026-11-29
>
> Meta 用 Llama 带火了开源大模型，2026 年又换成 Muse 品牌，半年里推出五款模型。本文讲清这些模型怎么区分、开源为什么变成了“晚一代再开放”，以及 Meta 怎么从只靠广告，开始直接卖 AI。

## 一句话定义

**Meta AI** = Facebook、Instagram、WhatsApp 背后那家公司的 AI 业务。它先用开放权重的 **Llama** 系列带动了全球的开源大模型浪潮，2026 年又成立了**超级智能实验室（MSL）**，把模型全部换成 **Muse** 品牌：最强的模型闭源，通过 Meta 自己的 App 和 API 提供；上一代模型和小模型则开放权重，让开发者下载后自己部署。

和 OpenAI、Anthropic 不同，Meta 不缺用户，Facebook、Instagram、WhatsApp 这些 App 每天有 36 亿人在用；它过去缺的是一个能排进第一梯队的模型。2026 年发生的事情，基本都是在补这一块。

## 从 Llama 到 Muse：模型换了一套团队

Llama 系列的主要节点如下：

| 时间 | 版本 | 意义 |
|------|------|------|
| 2023 年 2 月 | LLaMA | 最初只给研究者申请，权重很快在网上流传开 |
| 2023 年 7 月 | Llama 2 | 开始允许商用，大量创业公司基于它做微调 |
| 2024 年 4 月到 7 月 | Llama 3 / 3.1 | 405B 大模型发布，开源模型第一次接近顶级闭源模型 |
| 2025 年 4 月 | Llama 4 | 最后一代 Llama，市场反响不及预期 |

Llama 的意义主要有三点：它证明了**开放权重的模型也可以接近闭源模型的水平**；它让“自己部署一个大模型”从很难变成了普通开发者也能做到的事；它还带出了一个庞大的微调生态，很多垂直领域的模型最早都是在 Llama 上改出来的。

需要说明的是，Llama 严格来说是“开放权重”而不是完全开源：权重可以下载，但许可证对月活超过 7 亿的大公司商用有限制，训练数据也没有公开。

![Llama 为什么重要](images/02-infographic-llama-significance.jpg)

转折点是 Llama 4。它发布时在排行榜上提交的是专门调过的实验版本，被质疑“刷榜”，实际用起来的表现也没能让外界满意。之后 Meta 做了一系列调整：

- **2025 年 6 月**：投资约 143 亿美元，拿下 Scale AI 49% 的股份，请来它的创始人 Alexandr Wang 担任首席 AI 官，随后成立超级智能实验室（MSL），把原来的研究团队和大模型团队都并了进去
- **2025 年 11 月**：首席 AI 科学家、图灵奖得主 Yann LeCun 离开 Meta，创办了做“世界模型”的新公司 AMI Labs
- **2026 年 4 月 8 日**：MSL 的第一个模型 **Muse Spark** 发布，不公开权重。Meta 称它达到同样的能力，预训练用的算力比 Llama 4 Maverick 少了一个数量级以上
- **2026 年 7 月 6 日**：关停官方的 Llama API 服务，开发者需要改用第三方平台托管的 Llama，或者自己部署

![Meta 公布的 Muse Spark 预训练算力效率对比图](images/05-muse-spark-compute-savings.jpg)
*图注：Meta 在 Muse Spark 发布博客里给出的对比图。蓝色虚线是 Muse Spark 系列模型在不同算力下的表现，纵轴是模型预测一个没见过的代码库的误差（越低越好），横轴是训练用的算力。要达到同样的水平，Llama 4 Maverick 用的算力是 Muse Spark 的 10.3 倍，DeepSeek-V3.1 是 8.2 倍，Kimi-K2 是 3.3 倍。这是 Meta 自己的测试结果。*

所以到了 2026 年下半年，Meta 的新模型都叫 Muse，Llama 只剩下已经发布的那些版本，不会再有新的旗舰。

![从 Llama 到 Muse](images/03-timeline-llama-to-muse.jpg)

## Muse 家族：半年推出了五款模型

从 4 月到 11 月，Meta 一共推出了五款 Muse 模型，加上 Muse Spark 自己的两次版本更新（8 月的 1.2 和 9 月的 1.3），节奏比 Llama 时期快了很多。这几款模型的定位差别很大，我们放在一张表里看：

| 模型 | 发布时间 | 定位 | 能不能下载权重 | 怎么用 |
|---|---|---|---|---|
| **Muse Spark** | 2026 年 4 月 | MSL 的第一款模型，现在 Meta AI 助手背后用的主要是它 | 不能 | meta.ai、Meta AI App，以及 WhatsApp、Instagram 里的 Meta AI |
| **Muse Glimmer** | 2026 年 8 月 | 300 亿参数的小模型，专门为在个人电脑上跑 Agent 优化 | 能，Apache 2.0 协议 | 下载到本地运行，没有 API 费用 |
| **Muse Wonder / Wonder Full** | 2026 年 10 月 | Meta 第一次推出的前沿级模型，主打长任务、记忆和编程 | 不能 | Wonder 走 Meta 的 API；Wonder Full 只给 Muse Code 订阅用户 |
| **Muse Spark Open** | 2026 年 10 月 | Muse Spark 1.3 的开放权重版，总参数 8160 亿，每次激活 420 亿 | 能，Muse 模型许可证 | 下载后用多卡服务器部署 |
| **Muse Ember** | 2026 年 11 月 | 最轻、最便宜的模型，负责 Agent 里大量重复的小任务 | 不能 | Meta 的 API |

其中有两点需要特别注意：

- **Wonder 才是现在最强的那一款**。它的 API 价格是每百万 token 输入 4 美元、输出 20 美元，和 Opus 5.5 处在同一个价位。Meta 自己的测试显示，它和 Fable 5.1、GPT-6 Astra 的跑分相当，在考察长期记忆的 MemoryBench 上分数更高；不过这些是 Meta 自己公布的成绩，实际效果最好还是拿自己的任务测一下才知道
- **能力更强的 Wonder Full 不开放 API**，只能在 Meta 的编程工具 Muse Code 里用。Muse Code 是 8 月推出的命令行编程 Agent，和 Claude Code、Codex 是同一类产品，需要订阅

![Muse Wonder 模型卡里的跑分对比表](images/06-muse-wonder-model-card-benchmarks.jpg)
*图注：Meta 在 Muse Wonder 模型卡里公布的跑分表，五列从左到右依次是 Wonder Full、Wonder、Claude Fable 5.1、GPT-6 Astra、Claude Opus 5.5，都是最高思考档位。上半部分是个人和专业 Agent 任务，中间是编程，最后一行是第三方的 Artificial Analysis 综合指数。灰底表示这一项的最高分。可以看到 Wonder 在记忆（MemoryBench）和长周期编程（DeepSWE、SWE-Marathon）上领先，但综合指数上 API 版 Wonder 是 52 分，低于 Opus 5.5 的 58 分。*

**Ember 是给 Wonder 打下手的**。Meta 的说法是“Wonder 负责规划，Ember 负责处理大量任务”：工具调用、拆分出来的编程小任务、信息抽取、解析长文档这类活交给 Ember，输入价格是每百万 token 0.1 美元，只有 Wonder 的四十分之一。按 Meta 给出的数据，Ember 在最高档位下完成一个任务的成本大约是 0.14 美元，综合能力和 Claude Haiku 5.5 的最高档位差不多，而后者的成本是它的 3 倍左右。

![Muse Ember 和 Claude Haiku 5.5、GPT-6 Luna 的能力与成本对比图](images/07-muse-ember-intelligence-vs-cost.jpg)
*图注：Meta 在 Muse Ember 发布博客里给出的对比图，数据来自 Artificial Analysis（2026 年 11 月 9 日）。纵轴是 Artificial Analysis 综合能力指数，横轴是完成一个任务的平均成本（美元），每个点代表一个思考档位。越靠左上角，说明花同样的钱能力越强。Ember 的成本是 Meta 按标价估算的。*

## 开源没有消失，只是晚了一代

在 Muse Spark 刚发布的时候，很多人的判断是“Meta 放弃开源了”。但从后面几个月的动作来看，更准确的说法是：**Meta 把开源的时间点往后推了一代。**

它现在的做法可以分成三层：

- **最新的前沿模型不开放**：Wonder、Wonder Full 只能通过 Meta 的 API 和产品使用
- **上一代旗舰隔几个月再开放权重**：Muse Spark 4 月发布时是闭源的，到 10 月 Wonder 已经推出之后，Meta 才放出了和 Spark 1.3 同一个基础模型的 Muse Spark Open
- **小模型直接开源**：Muse Glimmer 从发布第一天起就能免费下载和商用

这样做的好处是，Meta 不用担心自己最强的模型被对手直接拿去用，同时又能让开发者社区、芯片厂商和推理框架继续围着自己的模型转。Spark Open 发布当天，Hugging Face、PyTorch、vLLM、SGLang 都同步给出了支持，英伟达、AMD、英特尔的芯片也都做了优化，这正是 Llama 时期积累下来的生态位置。

不过“开放”的程度也不一样，选的时候要看清许可证：

| 模型 | 许可证 | 对开发者意味着什么 |
|---|---|---|
| Muse Glimmer | Apache 2.0 | 可以随意商用、修改和再发布，限制最少，比 Llama 还宽松 |
| Muse Spark Open | Muse 模型许可证 | Meta 自己写的许可证，不属于开源促进会（OSI）认可的开源协议，商用前要仔细看条款 |
| Llama 系列 | Llama 社区许可证 | 月活超过 7 亿的公司商用需要单独申请授权 |

另外要注意的是，Meta 给 Spark Open 的定位是“美国目前最强的开放权重模型”，加了“美国”这个限定。这也从侧面说明，在全球开放权重模型的第一梯队里，千问、DeepSeek、GLM、Kimi 这些国产模型仍然占了很大一部分位置，Meta 现在是在追赶，而不是像 Llama 3 那时候一样领跑。

## 从只靠广告，到开始直接卖 AI

过去讲 Meta 的 AI，通常会说一句：**Meta 不靠卖 AI 赚钱，AI 是为广告服务的。** 这句话到现在仍然成立，三季度 Meta 的总收入是 646 亿美元，其中广告收入 631 亿美元，占了 97% 以上。AI 让广告投放更精准、内容推荐更好，这依然是它最直接的回报。

但从 2026 年下半年开始，Meta 也开始直接拿 AI 赚钱了，主要有四个方向：

- **Muse App**：9 月推出的个人 Agent 应用，可以连接邮箱、日历，替你完成购物这类任务。到三季度财报会时用户已经超过 1000 万，设置好 Muse 的人里大约 25% 每天都在用。Meta 打算让大部分用户免费使用，从用户通过它完成的购物交易里分成；想用最强模型、需要更多 token 的重度用户则要付费
- **Muse Code 订阅**：面向开发者的编程 Agent，最强的 Wonder Full 只放在这里
- **模型 API**：Wonder、Ember 都通过 Meta 自己的 API 按量收费。这和 2026 年 7 月关停 Llama API 并不矛盾，Meta 关掉的是免费模型的托管服务，卖的是自己闭源的新模型
- **出租算力**：扎克伯格在 2026 年 5 月的股东大会上说，几乎每周都有公司来问 Meta 能不能提供 API、卖一些算力给它们，做云服务“肯定在考虑范围内”；7 月又有报道称 Meta 正在筹备对外出售算力的云业务，不过截至目前还没有正式推出

另外，Meta 和雷朋合作的 AI 眼镜、带屏幕的 Meta Ray-Ban Display，也是它把 AI 放进硬件的主要方式。三季度财报里，Meta 表示会把元宇宙业务（Reality Labs）的部分投入转到 AI 上，预计这个部门 2027 年的亏损会从 2026 年的 180 亿到 190 亿美元收窄到 150 亿美元左右。

所以现在再看 Meta，AI 既是给广告业务提效的工具，也开始成为一门独立的生意。Muse App 的分成模式能不能跑通，是接下来最值得观察的地方：Meta 预计每个 Muse 用户最终带来的收入，会超过它现在社交 App 用户的人均收入，同时还要在明年把 Muse 的算力成本降低到原来的十分之一以下。

## 投入有多大：三季度第一次花得比赚得多

做这些事情的代价非常高。我们来看一下 Meta 2026 年第三季度的几个数字：

| 项目 | 2026 年第三季度 |
|---|---|
| 总收入 | 646 亿美元，同比增长 26% |
| 资本支出（主要是服务器和数据中心） | 349 亿美元，比一年前多了约 80% |
| 经营活动现金流 | 328 亿美元 |
| 自由现金流 | 负 21 亿美元 |
| 员工人数 | 66775 人，比一年前少了 15% |

这一季，Meta 花在服务器和数据中心上的钱第一次超过了业务本身赚回来的现金，自由现金流变成了负数。全年的资本支出预计在 1350 亿到 1450 亿美元之间，财报里对 2027 年的说法是还在做预算，但会“继续积极投入”。

这也解释了 Meta 为什么要卖 API、卖订阅、考虑出租算力：投入已经大到单靠广告提效很难说清回报，需要有新的收入来源分担这部分投入。不过 Muse App、Muse Code 和 API 都才推出两三个月，Meta 的财报里也还没有单独列出这部分收入，**这些新业务能赚多少钱，还需要再观察几个季度的数据。**

## 国内能用吗？

Meta AI 助手、Muse App、Muse Code 和 Meta 的模型 API 目前都**不对中国大陆用户提供服务**。能用的是开放权重的模型，权重下载后在本地运行，不依赖 Meta 的在线服务：

- **Muse Glimmer**：最适合个人开发者。4 位量化后不到 20GB，一张 24GB 显存的消费级显卡（比如 RTX 4090）或者 32GB 内存以上的苹果电脑就能跑，Ollama、LM Studio、llama.cpp 都已支持
- **Muse Spark Open**：完整版的权重约 1.5TB，需要多卡服务器才能部署，更适合企业；量化到很低精度后，512GB 内存的 Mac Studio 也能跑，但速度只有每秒 20 个 token 左右
- **Llama 系列**：已经发布的权重仍然可以下载使用，但不会再有新版本

如果你在国内找开源大模型，选择其实更多：千问（Qwen）、DeepSeek、智谱 GLM、Kimi、MiniMax 都在持续开放主力模型的权重，中文能力普遍更好，也有国内的 API 服务可以直接调用。

## 开发者现在该怎么选？

如果你的项目以前是基于 Llama 做的，可以按下面的情况来考虑：

- **继续用 Llama**：已经上线、效果稳定的项目可以先不动，但 Llama 不会再有新版本，官方 API 也已经关停，新项目不建议再把它当作默认底座
- **想要本地跑、能放心商用**：Muse Glimmer 用的是 Apache 2.0 协议，限制比 Llama 少；同一档的还有 Google 的 Gemma 和千问的小尺寸模型，最好放在一起拿自己的任务对比一下
- **需要大模型、要自己部署**：可以把 Muse Spark Open 和千问、DeepSeek、GLM、Kimi 的开放权重旗舰放在一起比较，除了跑分，也要看许可证条款和部署需要的显卡数量
- **只想调用最强的模型**：Muse Wonder 在海外可以通过 API 使用，但国内用不了，国内用户可以直接选国产模型的 API

还有一个常见的误会是：Meta 当年开源是因为情怀，现在不开源了是背叛。实际上，开源对 Meta 来说一直都是一个商业选择：在它的模型落后时，用开源抢开发者、抢生态位置、打击靠卖模型赚钱的对手；当它有了前沿模型、也想直接卖 AI 的时候，就把最强的留给自己，把上一代拿出来开放。理解了这一点，以后再看 Meta 开放或者不开放某个模型，就不会觉得意外了。

## 时效性提醒

Meta 的 AI 业务在 2025 到 2026 年间变动得非常快，下面这些内容最容易过时：

- **模型**：Muse 家族半年里推出了五款模型，Muse Spark 也在持续更新版本；Meta 以后还会开放哪些模型的权重，以官方公告为准
- **价格和订阅**：Wonder、Ember 的 API 价格和 Muse Code 的订阅套餐都刚推出不久，后续可能会调整
- **跑分**：文中提到的模型成绩大多是 Meta 自己公布的，第三方评测的结果可能不一样
- **云服务**：对外出售算力目前还停留在报道和规划阶段，Meta 还没有正式推出
- **组织架构**：MSL 成立后已经调整过多次，转向的原因部分来自公开报道和财报会发言，不完全是官方表述

**建议**：以 Meta 官方博客和开发者平台的最新公告为准

- Meta AI：https://www.meta.ai
- Meta 开发者平台（Muse API、Muse Code）：https://dev.meta.ai
- Meta 在 Hugging Face 上的开放权重模型：https://huggingface.co/meta-models

💬 **互动话题**：Meta 现在“最新的不开放，上一代再开放”，你觉得晚几个月开放的模型，对开发者还有多大吸引力？

📖 **相关阅读**：

- [3分钟搞懂Llama](../../03-models/05-llama/README.md) - Llama 模型本身的介绍
- [3分钟搞懂开源大模型](../../03-models/14-open-source-llm/README.md) - 开源模型怎么选
- 3分钟搞懂开源和闭源 - 开源和闭源的基本概念
- [3分钟搞懂Google AI](../03-google-ai/README.md) - 同样是闭源旗舰加开源小模型 Gemma 的打法
- [3分钟搞懂OpenAI](../01-openai/README.md) - Muse Wonder 要追赶的对手之一
- [3分钟搞懂中国AI公司版图](../10-china-ai-landscape/README.md) - 国产开源模型的主力都在这里

**资料来源**：

- Meta 官方博客，Muse Spark 发布（2026-04-08，文中算力效率对比图出处）：https://ai.meta.com/blog/introducing-muse-spark-msl/
- Meta 开发者博客，Muse Glimmer 发布：https://dev.meta.ai/resources/blog/build-with-muse-glimmer
- VentureBeat，Muse Glimmer 以 Apache 2.0 协议开源（2026-08-10）：https://venturebeat.com/technology/meta-returns-to-open-source-with-muse-glimmer-an-apache-2-0-licensed-30b-parameter-ai-model-optimized-for-agents-available-now
- Meta 官方博客，Muse Wonder 发布（2026-10-12）：https://research.meta.ai/blog/muse-wonder
- TechCrunch，Meta 发布首个前沿模型 Muse Wonder（2026-10-12）：https://techcrunch.com/2026/10/12/meta-releases-its-first-frontier-model-muse-wonder/
- Hugging Face，Muse Spark Open 发布（2026-10-15）：https://huggingface.co/blog/meta-muse-spark-open
- PyTorch 官方博客，Muse Spark Open 开放权重（2026-10-15）：https://pytorch.org/blog/muse-spark-open/
- Muse Wonder 模型卡（文中跑分表出处）：https://research.meta.ai/static/muse-wonder-model-card
- Meta 官方博客，Muse Ember 发布（2026-11-09，文中能力与成本对比图出处）：https://research.meta.ai/blog/muse-ember
- TechCrunch，Meta 发布 Muse Ember（2026-11-09）：https://techcrunch.com/2026/11/09/meta-releases-muse-ember-a-new-lightweight-model-for-agent-execution/
- TechCrunch，Muse 用户超过 1000 万（2026-10-21）：https://techcrunch.com/2026/10/21/meta-says-muse-has-over-10m-users-with-shopping-a-top-activity/
- Meta 2026 年第三季度财报（2026-10-21）：https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Third-Quarter-2026-Results/default.aspx
- CNBC，Meta 筹备出售算力的云业务（2026-07-01）：https://www.cnbc.com/2026/07/01/meta-stock-cloud-ai-compute.html
- TechRadar，扎克伯格称云业务“肯定在考虑范围内”：https://www.techradar.com/pro/meta-cloud-computing-business-definitely-on-the-table-mark-zuckerberg-says-excess-data-center-capacity-could-be-used-to-enter-the-market
- The New Stack，Meta 从 Llama 转向 Muse Spark：https://thenewstack.io/meta-abandons-llama-spark/
- Wikipedia，Meta 超级智能实验室：https://en.wikipedia.org/wiki/Meta_Superintelligence_Labs
- BNN Bloomberg，Yann LeCun 的 AMI Labs 融资：https://www.bnnbloomberg.ca/business/company-news/2026/03/10/ex-meta-ai-chief-yann-lecuns-ami-raises-us103-billion-for-alternative-ai-approach/

---

⬅️ 上一篇：[3分钟搞懂Google AI](../03-google-ai/README.md) ｜ [📚 返回目录](../README.md) ｜ 下一篇：[3分钟搞懂微软AI](../05-microsoft-ai/README.md) ➡️
