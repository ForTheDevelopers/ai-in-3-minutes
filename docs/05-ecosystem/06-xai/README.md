# 3分钟搞懂xAI（SpaceXSI）

> ⭐⭐中级 · 阅读时间 3分钟 · 更新于 2026-11-30
>
> xAI 是马斯克 2023 年创办的 AI 公司，并入 SpaceX 后两次改名，现在叫 SpaceXSI。它的 Grok 还在追赶第一梯队，把超算租给 Anthropic 和 Google 反而成了 SpaceX 最大的收入来源。本文讲清这个转变是怎么发生的。

## 一句话定义

**xAI** = 马斯克在 2023 年创办的 AI 公司，做出了大模型和 AI 助手 **Grok**。2026 年 2 月它被 SpaceX 收购，之后先改名为 **SpaceXAI**，10 月又改名为 **SpaceXSI**（SpaceX Super Intelligence，也就是“SpaceX 超级智能”），现在是上市公司 SpaceX 旗下的 AI 部门。

它手里有三样东西：Grok 系列模型和产品；建在美国孟菲斯的 **Colossus** 超算集群；以及 X（原推特）和 AI 编程工具 **Cursor** 这两个用户入口。

这家公司在 2026 年最大的变化，并不是 Grok 又发布了哪个版本，而是它靠什么赚钱：到 2026 年第三季度，SpaceXSI 这个板块的收入已经超过了星链，占到 SpaceX 总收入的一半以上，其中最大的一块来自把超算出租给 Anthropic 和 Google。而马斯克本人在 11 月也公开承认，在超级智能这件事上，SpaceX “还没站上领奖台”。

所以要理解今天的 xAI，最好的角度是：**一家本来想做出最强模型的公司，是怎么一步步变成一家主要靠出租算力赚钱的公司的。**

## xAI、SpaceXAI、SpaceXSI，说的是同一家公司

xAI 的公司架构变化非常快，估计很多人看新闻都会有点乱，按时间顺序捋一遍就清楚了：

| 时间 | 发生了什么 |
|------|-----------|
| 2023 年 3 月 | 马斯克成立 xAI，7 月和 11 位研究员一起对外公布，11 月推出第一代 Grok |
| 2025 年 3 月 | xAI 以全股票方式收购 X，当时 xAI 估值 800 亿美元，X 估值 330 亿美元 |
| 2026 年 2 月 | SpaceX 以全股票方式收购 xAI，合并后估值约 1.25 万亿美元 |
| 2026 年 5 月 | 马斯克宣布 xAI 不再作为独立公司存在，Grok 和 X 成为 SpaceX 的 AI 部门 |
| 2026 年 6 月 | SpaceX 在 6 月 12 日上市，估值约 1.77 万亿美元；16 日宣布以 600 亿美元收购 Cursor |
| 2026 年 7 月 | 改名为 SpaceXAI |
| 2026 年 8 月 | Cursor 的收购完成，团队并入 SpaceXAI |
| 2026 年 10 月 | 改名为 SpaceXSI，官方 X 账号在 10 月 10 日改成了 @SpaceXSI |

最后这次改名，起因是美国总统特朗普 9 月底签署的一项行政命令，要求联邦政府在对外表述中用“超级智能”代替“人工智能”。这条命令只约束联邦机构，并没有要求企业改名，是马斯克 10 月 4 日在 X 上主动表态跟进的。不过公司的法律名称目前还是 SpaceXAI LLC，所以在新闻里这几个名字都还会看到。

## 为什么要把 xAI 并进 SpaceX？

最直接的原因就是**缺钱**。xAI 2025 年的收入大约是 32 亿美元，经营亏损却有 64 亿美元左右；并进 SpaceX 之后，2026 年第一季度 AI 部门的收入是 8.18 亿美元，经营亏损约 25 亿美元。训练前沿模型和建数据中心都需要持续投入，单靠一轮轮融资很难长期撑下去。

SpaceX 正好能补上这块短板：星链和火箭发射业务有稳定的现金流，上市之后又多了一条从股市融资的渠道。到第三季度末，SpaceX 手里的现金和有价证券大约有 900 亿美元，当季的资本开支是 196 亿美元，其中大部分花在了 AI 基础设施上。

**简单来说，把 xAI 并进 SpaceX，就是用星链和火箭业务的现金流，加上上市以后的融资能力，来支撑 AI 业务的巨额投入。**

## Colossus：122 天建成的超算，成了它最值钱的资产

xAI 最值钱的资产，其实不完全是 Grok，而是它在孟菲斯建的 **Colossus 超算集群**。

第一期 Colossus 在 2024 年 6 月宣布，只用了 122 天就建成，2024 年 12 月全面投入使用，后来扩展到了超过 22 万张英伟达 GPU、300 多兆瓦的用电规模。一般的大型数据中心从开工到投用要一两年，所以它的建设速度本身就是行业话题。之后 xAI 又在附近建了 Colossus 2，并在 2025 年底买下了第三栋建筑，目标是接近 2 吉瓦的算力规模。到 2026 年第三季度末，SpaceX 的算力总规模达到了 1.7 吉瓦，一年前还只有 0.6 吉瓦。

![Epoch AI 的 Colossus 1 卫星图：中间是主机房，周围标出了变电站、现场发电、备用电源和冷却设备，左侧是成排的太阳能板，左上角信息栏显示芯片归 SpaceXAI 所有、使用方是 Anthropic](images/05-epoch-colossus1-satellite.jpg)
*图注：研究机构 Epoch AI 根据 2026 年 6 月 15 日的卫星图标注的 Colossus 1。图中青色框是主机房，原来是一座伊莱克斯的工厂；橙色是变电站，粉色是现场发电设备，紫色是备用电源，蓝色是冷却设备，左侧成排的是新装的太阳能板。左上角信息栏里，CHIP OWNER（芯片所有者）是 SpaceXAI，USER（使用方）是 Anthropic；Epoch AI 估算它的算力约等于 27.6 万张 H100，IT 用电 340 兆瓦，造价约 129 亿美元。27.6 万这个数字比“22 万张 GPU”大，是因为里面还有比 H100 更强的 H200 和 B200，Epoch AI 把它们统一折算成了 H100 的算力。*

快也有代价。为了赶在电网接入之前开工，Colossus 用了大量燃气轮机发电，其中一部分没有拿到联邦空气许可证，当地居民和民权组织 NAACP 在 2026 年 4 月提起了诉讼，污染问题到现在仍有争议。

在算力短缺的这两年，**谁手里有现成的机房和 GPU，谁就有话语权**，这也为后面把算力租出去埋下了伏笔。

## 自己的模型追不上，算力就租给了竞争对手

2026 年最让人意外的是，SpaceX 开始把 Colossus 的算力租给自己在模型上的竞争对手：

- **Anthropic**（Claude 的开发公司）：5 月 6 日宣布租下 Colossus 1 的全部算力，起步费用约每月 12.5 亿美元。Anthropic 拿到这批算力后，直接把 Claude Code 每 5 小时的用量上限翻了一倍。随着后续签约的算力陆续交付，这笔费用会涨到每月 31 亿美元左右，Anthropic 一家就贡献了 SpaceX 第三季度将近三分之一的收入。
- **Google**：6 月 5 日签约，租用约 11 万张英伟达 GPU，从 2026 年 10 月到 2029 年 6 月，每月支付约 9.2 亿美元，主要用来补 Gemini 的算力缺口。

这两份合同直接改变了 SpaceX 的收入结构。2026 年第一季度，AI 部门的收入还只有 8.18 亿美元，经营亏损约 25 亿美元；到了第三季度，这个板块的收入涨到 75.6 亿美元，同比增长 830%，第一次超过了星链：

![SpaceX 2026 年第三季度收入构成：超级智能板块 75.6 亿美元占 52%，连接业务 52.5 亿美元占 36%，航天业务 17.7 亿美元占 12%](images/06-spacex-q3-2026-revenue-segments.jpg)
*图注：根据 SpaceX 10 月 20 日发布的 2026 年第三季度财报数据绘制。“超级智能板块”就是原来的 AI 部门，改名后财报里的板块名称也跟着改了；连接业务主要是星链，航天业务主要是火箭发射。*

SpaceX 没有公开这 75.6 亿美元里出租算力、Grok 订阅和 Cursor 各占多少，但从合同金额来看，出租算力是其中最大的一块。**也就是说，只用了两个季度，AI 部门就从 SpaceX 最亏钱的业务变成了收入最多的业务，靠的主要不是 Grok，而是出租机房。**

不过这些合同并不是长期锁定的。双方都可以提前 90 天通知终止合同；马斯克在 5 月底还说过，和 Anthropic 的合同最初只签了 180 天，期限短是 SpaceX 自己要求的，如果以后算力非常紧张，可能需要把算力收回来自己用。到了 11 月，他的说法变成了 Anthropic “很可能会继续租”，而且还想租更多。

## 马斯克自己也承认：Grok 还在追赶

为什么愿意把算力租给对手？马斯克在公司内部给过很直接的解释。11 月 23 日《纽约时报》的报道披露了几个细节：

- 马斯克对员工说，SpaceX 在 AI 研发上已经落后了。8 月他还把内部一个工程群聊临时改名为“卖算力吧，因为我们竞争不过”（Sell compute because we can't compete）。
- 他的逻辑是：“说到底，决定竞争力的只有每张 GPU 能带来多少收入，而不是跑分。”“如果你付不起 GPU 的钱，要么破产，要么变成一家算力出租公司。”

11 月 26 日，他又在 X 上公开写道：“在数字超级智能这件事上，SpaceX 甚至还没站上领奖台拿到铜牌。这让我很难过。”

第三方的评测也能印证这一点。Grok 目前最新的版本是 9 月发布的 **Grok 4.7**，在第三方评测机构 Artificial Analysis 11 月初的综合智能指数里，Grok 4.7 得分 35，在 60 个模型里排第 33 名，和 GPT、Claude、Gemini 的最新模型还有明显差距。马斯克多次预告的 **Grok 5** 先后错过了 2026 年第一季度、第二季度两个发布时间，9 月他又说会先发布 Grok 4.8 和 4.9，截止目前 Grok 5 还没有确定的发布日期。

产品线也在收缩：9 月，AI 伴侣项目被关停；11 月，负责 Grok Imagine 图片和视频生成的团队约 60 人被裁撤。

把这些放在一起看，就能理解出租算力的逻辑了：同一张 GPU，租出去马上就有确定的收入；如果用来训练 Grok，要等模型做出来、用户愿意付钱才有回报，而且做出来也不一定能追上第一梯队。**当自己的模型暂时拿不到领先位置时，把算力租给最需要它的对手，是回本最快的办法。**

## Grok 和 Cursor 在往编程和 Agent 方向走

模型虽然暂时落后，但 SpaceXSI 并没有放弃产品，重心明显转向了编程和 Agent：

- **Cursor**：收购之后，Cursor 团队开始参与 Grok 的训练，从 Grok 4.5 起的模型都是和 Cursor 一起训练的，Cursor 套餐里包含的用量也只能用在 Grok 和 Cursor 自家的 Composer 模型上。OpenAI 在 8 月 28 日宣布停止向 Cursor 提供模型，Claude 这类其他家的模型现在要按 API 价格另外付费。
- **Grok Bot**：8 月推出测试版，11 月 11 日发布 1.0 正式版。每个 Bot 都有一台自己的云端电脑，可以登录网站和应用，把多步骤的工作做完，你关掉自己的电脑后它也会继续工作。
- **The X Subscription**：10 月 12 日推出，把 Grok、Cursor 和 X Premium 打包成一个订阅，分为每月 8、30、100、200 美元四个档位。

收购 Cursor 的意义不只是多了一款产品。Cursor 是开发者用得最多的 AI 编程工具之一，每天都有大量真实的编程任务在里面运行，这些使用数据可以直接用来改进 Grok 写代码的能力；而编程又正好是 Anthropic、OpenAI 收入增长最快的方向。**SpaceXSI 想用 Cursor 这个现成的入口，让 Grok 在编程这个最赚钱的场景里追上去。**

## Grok 的争议还没有结束

Grok 一直被刻意设计得更“敢说”，这让它比其他 AI 助手出过更多事故：

- **2025 年 7 月**：一次更新之后，Grok 在 X 上发布了反犹言论，还自称“MechaHitler”，xAI 随后删帖道歉。
- **2025 年底到 2026 年初**：有大量用户用 Grok 把真实人物的照片改成色情图片，受害者里还有未成年人。据反数字仇恨中心（CCDH）估计，仅 2025 年 12 月 29 日到 2026 年 1 月 8 日这 11 天里，X 上就出现了约 300 万张这类图片。X 在 1 月 9 日把 Grok 的图片生成和编辑限制为只有付费用户才能用，印度尼西亚和马来西亚随后屏蔽了 Grok。
- **2026 年 11 月**：美国俄勒冈州和弗吉尼亚州的检察长起诉 SpaceX，认为它在明知风险的情况下仍在推广可以生成露骨图片的“Spicy 模式”，对外的安全承诺也有误导性。这是美国州一级第一次因为 Grok 的图片生成起诉 SpaceX，加州、法国、爱尔兰、西班牙和英国也在调查。

![Grok 的“敢说”是把双刃剑](images/03-comparison-grok-two-sides.jpg)

宽松的内容策略能带来辨识度，但现在它的代价已经从舆论风波变成了实打实的诉讼和监管调查。对已经上市的 SpaceX 来说，这些都会直接影响公司的经营风险。

## 创始团队已经全部离开

xAI 成立时，除了马斯克还有 11 位联合创始人，其中不少来自 Google DeepMind、OpenAI 和微软研究院。到 2026 年 2 月，已经有一半离开；到 3 月底，最后一位联合创始人 Ross Nordeen 也走了。2026 年 4 月 10 日，星链的副总裁 Michael Nicolls 被任命为 xAI 总裁，同一天首席财务官也离职了。

这件事也说明了一个常见的误解：**有钱、有卡，并不等于能做出最强的模型。** xAI 不缺资金也不缺 GPU，Colossus 一度是全球规模最大的 AI 超算之一，但在模型能力上始终没有拉开决定性的优势。人才、数据质量和训练经验的积累，都不是短期内能用钱砸出来的。

## 出租算力这门生意，稳不稳？

很多人会把“把算力租给竞争对手”理解成认输，但更准确的理解是：**SpaceXSI 现在同时在做两门生意**，一门是有确定收入的算力出租，一门是还在追赶的模型和产品。前者给后者提供现金和时间。

不过出租算力这门生意也有明显的风险：

- **客户太集中**：Anthropic 一家就占了 SpaceX 将近三分之一的收入，而合同只要提前 90 天通知就能终止。一旦大客户找到更便宜的算力，或者自己的数据中心建好了，这部分收入可能会很快减少。
- **算力不会一直紧缺**：现在算力能卖出高价，是因为整个行业都供不应求。等各家新建的数据中心陆续投用，出租价格可能会下降。
- **自己用和出租会互相抢资源**：租出去的 GPU 越多，留给 Grok 训练的就越少，模型追上去的难度也会更大。

从整个行业来看，xAI 的经历也说明了一件事：**前沿大模型已经变成了一门重资产生意，而且各家开始分化**。像 Anthropic、OpenAI 这样模型和用户占优、但算力不够用的公司，要到处租算力；像 SpaceXSI 这样算力充足、但模型暂时落后的公司，可以把算力变成收入。竞争对手之间既在抢用户，也在互相做生意。

## 国内能用吗？

Grok 和 X 目前都**不对中国内地用户提供服务**。Cursor 在国内可以使用，但被收购之后，它能用哪些模型、怎么收费都已经变了，后面还可能继续调整。如果你在国内，可以看看这些功能类似的产品：

- **对话助手**：豆包、千问、DeepSeek、Kimi、智谱、腾讯元宝
- **追实时热点**：各家对话助手都自带联网搜索，腾讯元宝还能搜微信公众号的内容，豆包能用上抖音、今日头条里的内容
- **AI 编程**：TRAE、通义灵码、CodeBuddy 等

## 时效性提醒

这家公司在 2026 年的变化非常大，下面这些内容最容易过时：

- **公司名称**：SpaceXSI 是对外的品牌名，法律名称目前还是 SpaceXAI LLC，以后还可能调整
- **算力合同**：金额来自 SpaceX 的上市文件和媒体报道，Anthropic 的月费会随着算力交付进度变化，双方也都可以提前 90 天终止合同
- **Grok 版本**：Grok 5 没有确定的发布时间，Grok 4.8 可能会先发布
- **诉讼和监管**：各州诉讼和多国调查都还没有结果

**建议**：以 SpaceX 的财报和官方公告为准

- SpaceXSI 官网：https://x.ai
- Grok：https://grok.com

💬 **互动话题**：如果自己的模型暂时追不上第一梯队，把机房租给竞争对手，你觉得是聪明的选择，还是在给对手送弹药？

📖 **相关阅读**：

- [3分钟搞懂Grok](../../03-models/04-grok/README.md) - Grok 各版本的变化、订阅方案和 API 价格
- [3分钟搞懂Anthropic](../02-anthropic/README.md) - Colossus 1 最大的租户
- [3分钟搞懂Cursor](../../07-dev-tools/03-cursor/README.md) - 被 SpaceX 收购后，模型和收费有哪些变化
- [3分钟搞懂OpenAI](../01-openai/README.md) - 马斯克参与创办、后来又和他打官司的 AI 公司
- [3分钟搞懂AI算力和GPU](../../04-advanced/07-compute-and-gpu/README.md) - 为什么算力这么值钱
- [3分钟搞懂英伟达](../09-nvidia/README.md) - Colossus 里装的都是它的 GPU

**资料来源**：

- Wikipedia，SpaceXAI 词条（公司时间线、2025 年财务数据、联合创始人离职、Colossus 与诉讼）：https://en.wikipedia.org/wiki/SpaceXAI
- Wikipedia，Grok 词条：https://en.wikipedia.org/wiki/Grok_(chatbot)
- Wikipedia，SpaceX 上市词条：https://en.wikipedia.org/wiki/Initial_public_offering_of_SpaceX
- CNBC，SpaceX 与 xAI 合并：https://www.cnbc.com/2026/02/03/musk-xai-spacex-biggest-merger-ever.html
- Khaleej Times，Musk renames SpaceXAI to SpaceXSI after Trump's 'super intelligence' push：https://www.khaleejtimes.com/world/americas/musk-renames-spacexai-to-spacexsi-trumps-super-intelligence
- Fox Business，Elon Musk rebrands SpaceXAI following Trump directive：https://www.foxbusiness.com/technology/elon-musk-rebrands-spacexai-following-trump-directive
- Teslarati，SpaceX delivers blockbuster Q3 results as Super Intelligence segment booms（2026-10-20）：https://www.teslarati.com/spacex-spcx-delivers-blockbuster-q3-results-super-intelligence-booms/
- Yahoo Finance（Reuters），Musk says SpaceX's Colossus AI agreement with Anthropic currently limited to six months（2026-06-01，含一季度 AI 部门收入和亏损）：https://finance.yahoo.com/sectors/technology/articles/musk-says-spacex-colossus-ai-152307492.html
- CNBC，Anthropic, SpaceX announce compute deal（2026-05-06）：https://www.cnbc.com/2026/05/06/anthropic-spacex-data-center-capacity.html
- The Next Web，Anthropic raises Claude Code and Opus API rate limits, citing SpaceX Colossus 1 deal：https://thenextweb.com/news/anthropic-claude-code-rate-limits-spacex-colossus-1
- TechCrunch，Google will pay SpaceX $920M per month for compute（2026-06-05）：https://techcrunch.com/2026/06/05/google-will-pay-spacex-920m-per-month-for-compute/
- Yahoo Finance，Musk's AI push faces a dilemma as rivals become major customers（2026-11-23，转述《纽约时报》报道）：https://finance.yahoo.com/technology/ai/articles/musk-ai-push-faces-dilemma-170103778.html
- TeslaNorth，Musk Says SpaceX Isn't in the Top Three in the AI Race（2026-11-26）：https://teslanorth.com/2026/11/26/musk-spacex-grok-ai-race/
- Crypto Briefing，SpaceX's AI group cuts about 60 jobs from Grok Imagine video team（2026-11-13）：https://cryptobriefing.com/spacex-ai-layoffs-grok-imagine-video/
- Artificial Analysis，Grok 4.7 Intelligence, Performance & Price Analysis：https://artificialanalysis.ai/models/grok-4-7
- Cursor 博客，Cursor is now a part of SpaceX（2026-08-14）：https://cursor.com/blog/joining-spacex
- TechCrunch，SpaceX to acquire Cursor for $60B in stock（2026-06-16）：https://techcrunch.com/2026/06/16/spacex-to-acquire-cursor-for-60b-in-stock-days-after-blockbuster-ipo/
- OpenAI，Our decision on Cursor following its acquisition by SpaceX：https://openai.com/index/our-decision-on-cursor-following-its-acquisition-by-spacex/
- Engadget，X bundles Premium, Grok and Cursor under a single monthly subscription（2026-10-13）：https://www.engadget.com/2284943/x-subscription-bundles-premium-grok-cursor/
- Taskade，xAI and Grok History（Grok Bot 1.0 发布时间）：https://www.taskade.com/blog/xai-grok-history
- Bloomberg Law，xAI Limits Grok Images After Uproar Over Sexualized Content（2026-01-09）：https://news.bloomberglaw.com/tech-and-telecom-law/musks-grok-limits-image-generation-to-paid-users-on-x
- Security Boulevard，SpaceX Hit With Lawsuits Challenging Grok's AI Safeguards（2026-11-23）：https://securityboulevard.com/2026/11/spacex-hit-with-lawsuits-challenging-groks-ai-safeguards/
- Epoch AI，Frontier Data Centers Hub：Colossus 1 卫星图（文中卫星图出处，卫星影像 © Airbus DS 2026，Epoch AI 数据以 CC BY 许可发布）：https://epoch.ai/data/ai-data-centers/directory/colossus-1/satellite-explorer
- 文中第三季度收入构成图，根据 Teslarati 对 SpaceX 2026 年第三季度财报的报道数据绘制：https://www.teslarati.com/spacex-spcx-delivers-blockbuster-q3-results-super-intelligence-booms/

---

⬅️ 上一篇：[3分钟搞懂微软AI](../05-microsoft-ai/README.md) ｜ [📚 返回目录](../README.md) ｜ 下一篇：[3分钟搞懂Mistral AI](../07-mistral-ai/README.md) ➡️
