# 3分钟搞懂英伟达（NVIDIA）

> ⭐⭐中级 · 阅读时间 6分钟 · 更新于 2026-11-12
>
> 英伟达单季收入已经做到 962 亿美元，九成以上来自卖给 AI 公司的数据中心算力。本文讲清它卖的到底是什么、CUDA 为什么难被替代、中国市场怎么丢掉的，以及黄仁勋辞职后它面临哪些风险。

## 一句话定义

**英伟达**（NVIDIA）= 1993 年成立的美国芯片公司，设计 GPU 以及配套的 CPU、网络设备和整柜服务器，再加上一套叫 **CUDA** 的软件平台，卖给云厂商和 AI 公司用来训练、运行大模型。它自己不生产芯片，制造交给台积电代工。

截止 2026 年 11 月，英伟达九成以上的收入来自数据中心，单季收入已经接近 1000 亿美元，是这轮 AI 热潮里赚钱最多的公司。11 月 11 日，联合创始人黄仁勋因为婚外情风波辞去了 CEO 职务，目前由首席财务官 Colette Kress 临时代理。

## 从游戏显卡到 AI 算力

英伟达是靠游戏显卡起家的。1993 年，黄仁勋和 Chris Malachowsky、Curtis Priem 一起创办了这家公司，1999 年推出 GeForce 256，并且把它命名为“GPU”（图形处理器），这个叫法后来成了整个行业的通用说法。

GPU 最初只是用来渲染游戏画面的。画一帧画面，需要同时算几百万个像素的颜色，所以 GPU 被设计成了有成千上万个小核心、能同时做大量简单计算的结构。这一点后来恰好和 AI 的需求对上了：神经网络训练的核心也是海量的乘法和加法，而且可以拆开同时算。

真正把 GPU 带进 AI 领域的，是下面几个节点：

| 时间 | 事件 | 意义 |
|---|---|---|
| 2006 年 | 推出 CUDA | 开发者可以用 C 语言这类常见的编程语言来调用 GPU 做通用计算，不再只能用来画图 |
| 2012 年 | AlexNet 用两张 GTX 580 游戏显卡训练，赢下 ImageNet 图像识别比赛 | 学术界发现用 GPU 训练神经网络快得多，深度学习开始爆发 |
| 2020 年 | 完成收购网络设备公司 Mellanox | 补上了把成千上万张卡连在一起的网络技术 |
| 2022 年底 | ChatGPT 发布 | 所有公司都开始抢 H100 训练大模型，英伟达的收入和市值一路飙升 |
| 2025 年 10 月 | 市值第一次突破 5 万亿美元 | 成为全球第一家市值超过 5 万亿美元的公司 |

所以英伟达今天的位置，并不是赶上风口临时转型的结果，而是把 GPU 通用计算这件事提前做了将近二十年。

## 收入九成以上来自数据中心

很多人对英伟达的印象还停在“打游戏的显卡”，但游戏业务在它的财报里已经越来越小了。

2026 财年（截至 2026 年 1 月 25 日），英伟达全年收入 2159 亿美元，同比增长 65%。到了 2027 财年，增长速度反而更快了：第一季度收入 816 亿美元，同比增长约 85%；第二季度（截至 2026 年 7 月）收入 962 亿美元，同比增长 106%，其中数据中心收入 890 亿美元；第三季度的官方指引是 1080 亿美元左右。

![英伟达 2026 财年第一季度到 2027 财年第二季度的季度收入柱状图，数据中心收入从 391 亿美元增长到 890 亿美元](images/01-quarterly-revenue-chart.jpg)
*图注：根据英伟达各季度财报数据绘制。绿色是数据中心收入，灰色是游戏、工作站、汽车等其他业务，最右边的虚线框是第三季度的官方指引。英伟达的财年编号比自然年大一年，2027 财年第二季度对应的是 2026 年 5 月到 7 月。*

从这张图可以看出，**数据中心一个业务就占了总收入的 92% 以上**，而其他业务这几个季度基本没怎么变。2027 财年第二季度，英伟达的毛利率是 75%，单季净利润接近 597 亿美元，也就是说每卖出 100 美元的东西，就有大约 62 美元变成了净利润，这在硬件公司里是非常少见的。

另外，从 2027 财年开始，英伟达改变了财报的分类方式：原来单独列出的游戏、专业可视化、汽车等几个业务，被合并成了一个叫“边缘计算”（Edge Computing）的板块，包括游戏显卡、工作站、汽车芯片、机器人等。第二季度这个板块的收入是 72 亿美元，只有数据中心的十二分之一左右。**游戏显卡已经不再单独公布收入，这本身也说明了它在英伟达内部的分量。**

**换句话说：这轮 AI 浪潮里，各家模型公司都在烧钱，而这些钱有很大一部分最终流到了英伟达的账上。**

## 卖的不只是一张卡

说英伟达是“卖显卡的”，其实已经不太准确了。大模型训练要把成千上万张 GPU 连在一起，当成一台超级计算机来用，所以英伟达现在卖的是一整套东西：

- **GPU**：负责主要的计算，比如 Blackwell、Rubin 系列。
- **CPU**：Grace，以及新一代的 Vera，负责调度任务、给 GPU 喂数据。
- **网络**：NVLink 负责把一个机柜里的几十张 GPU 连成一个整体，InfiniBand 和以太网交换机负责把很多个机柜连起来，这部分技术主要来自当年收购的 Mellanox。
- **整柜系统**：比如 NVL72，一个机柜里装 72 张 GPU，买回去接上电和水冷就能用。
- **软件**：CUDA、各种加速库，以及 Nemotron 系列开源模型。

这套做法的好处是，客户买的是一个已经调好的整体，不用自己去拼不同厂商的零件；**代价是一旦用了英伟达的整柜方案，换成别家的成本会更高**。这也是为什么英伟达的竞争对手越来越难只靠“单张卡更便宜”来抢客户。

![英伟达官方发布的 Vera Rubin 平台图，一整排机柜并排摆放](images/02-vera-rubin-platform.jpg)
*图注：英伟达 2026 年 1 月发布 Rubin 平台时的官方配图。英伟达卖给数据中心的不是单张显卡，而是这样一整排装好了 GPU、CPU、交换机和线缆的机柜。图片来自英伟达新闻中心。*

## CUDA：软件生态才是真正的护城河

**CUDA** 是英伟达 2006 年推出的并行计算平台。当时没什么人看好：GPU 是拿来渲染画面的，为什么要让它做通用计算？

但英伟达坚持投了将近二十年，把整个软件栈都铺满了：底层驱动、数学库、深度学习加速库，以及各种框架的适配。到今天，PyTorch 这类主流框架默认就是跑在 CUDA 上的，大量的论文代码、开源项目、公司内部的训练脚本，也都是基于 CUDA 写的。

结果就形成了一个自我强化的循环：

```
开发者都用 CUDA
 → 框架优先适配 CUDA
   → 新芯片没有生态就没人买
     → 开发者更没理由离开 CUDA
```

这也是为什么 AMD、英特尔的芯片纸面参数并不差，市场份额却一直上不去：**问题不在硬件，而在生态**。

![CUDA 的飞轮](images/02-infographic-cuda-flywheel.jpg)

不过这条护城河也在被慢慢削弱。一方面，PyTorch、OpenAI 的 Triton 这类工具在中间加了一层，开发者写的代码不再直接依赖 CUDA，换芯片时需要改的地方变少了；另一方面，大模型公司的推理代码相对集中，愿意专门投入工程师去适配其他芯片。所以对普通开发者来说，CUDA 仍然是最省事的选择，但对少数几家超大客户来说，**离开 CUDA 已经从“做不到”变成了“值不值得做”**。

## 一年一代，重心转向推理

英伟达把数据中心芯片的更新节奏压缩到了大约一年一代：Hopper（H100）之后是 Blackwell，Blackwell 之后是 Rubin。

2026 年 1 月的 CES 上，英伟达发布了 Rubin 平台，一口气推出了六款芯片。按官方说法，Vera Rubin NVL72 的每 Token 推理成本可以降到 Blackwell 的十分之一，每兆瓦电力能产出的 Token 数量提升了十倍。到 2027 财年第二季度，Vera Rubin 已经全面量产，CoreWeave、谷歌云、微软 Azure、甲骨文云等都已经有机柜在运行了。按照 3 月 GTC 大会公布的路线图，后面还有 2027 年的 Rubin Ultra 和 2028 年的 Feynman。

![GTC 2026 主题演讲中的英伟达产品路线图，从左到右是 Blackwell、Rubin、Feynman 三代平台](images/03-gtc2026-roadmap.jpg)
*图注：2026 年 3 月 GTC 大会主题演讲上展示的路线图，标题意思是“从芯片到机柜再到 AI 工厂，每年带来成倍的提升”。从左到右依次是 2024 年的 Blackwell、2026 年开始的 Rubin（包括 2027 年的 Rubin Ultra）和 2028 年的 Feynman，每一代都同时更新 GPU、CPU、网络芯片和机柜。其中 LP30、LP35、LP40 是基于 Groq 技术的推理芯片。图片来自 TechNews 科技新报的现场报道。*

比芯片型号更值得注意的，是英伟达主打的卖点变了：从“训练更快”转向了**“把推理的成本压下来”**。

这个转向不难理解。前两年行业的焦点是训练，比的是谁能训出更强的模型；现在 Agent 大规模跑起来之后，**推理才是持续烧钱的大头**。我们知道一个 Agent 干一个活往往要来回循环几十轮，每一轮都要调用一次模型、消耗一次算力，谁能把每个 Token 的成本降下来，谁就能在下一阶段占据主动。

英伟达在推理上的另一个动作，是 2025 年 12 月和推理芯片公司 Groq 达成的技术授权协议：英伟达获得 Groq 推理技术的非独家授权，同时把 Groq 的创始人兼 CEO Jonathan Ross 和一批核心工程师招进了公司。双方没有公布金额，媒体估计在 200 亿美元左右。这笔交易没有采用收购的形式，Groq 仍然作为一家独立公司继续运营。到了 2026 年，英伟达已经推出了基于这套技术的 Groq 3 LPX 推理加速机柜，**专门用来补上 GPU 在低延迟推理上的短板**。

## 最大的客户，也最想摆脱它

英伟达的风险，首先在于收入太集中。根据 2027 财年第二季度的 10-Q 文件，**上半年前三大直接客户分别贡献了 16%、15%、13% 的收入，合计 44%**；而在 2023 财年，还没有任何一个直接客户的占比超过 10%。

偏偏这几家超大云厂商，全都在自研 AI 芯片：

| 公司 | 自研芯片 |
|---|---|
| 谷歌 | TPU |
| 亚马逊 | Trainium |
| Meta | MTIA |
| 微软 | Maia |

而且变化不只是“自己用”。谷歌已经开始把 TPU 卖给外部客户，Anthropic 是其中之一，据报道 Meta 也在和谷歌谈 TPU 的采购；OpenAI 则在 2025 年和 AMD、博通分别签了芯片合作协议。**最大的客户同时也是最想摆脱它的人**，这是英伟达长期面临的最大隐患。

英伟达应对的办法之一，是反过来投资自己的客户：2025 年 9 月，它和 OpenAI 签了意向书，计划随着 OpenAI 的算力逐步部署，分批投资最多 1000 亿美元；同年 11 月，又宣布向 Anthropic 投资最多 100 亿美元；此外还向英特尔投资了 50 亿美元。这些投资能帮英伟达绑定客户，但也引来了不少质疑：**英伟达投钱给 AI 公司，AI 公司再拿这些钱回头买英伟达的芯片，一部分收入的增长可能并没有看上去那么扎实**。黄仁勋在 2026 年 2 月也表示，对 OpenAI 的 1000 亿美元“从来不是一个承诺”，会一步一步来投。

## 中国市场：从重要市场到几乎为零

中国曾经是英伟达非常重要的市场，但在出口管制和中国本土替代的双重影响下，这块业务已经基本停滞了：

- **2022 年起**：美国开始限制 A100、H100 等高端芯片对华出口，英伟达推出了降低规格的中国特供版，比如 H20。
- **2025 年 4 月**：H20 也被要求申请出口许可，英伟达为此计提了 45 亿美元的损失。
- **2025 年下半年**：美国放行了 H20，但中国方面以安全风险为由约谈英伟达，并且引导国内企业不要采购。
- **2025 年 12 月**：美国批准向中国出售 H200，条件是美国政府抽取 25% 的销售收入；但截止 2026 年 5 月，美国商务部长表示，因为中国方面限制进口，实际一张都没有卖出去。
- **2027 财年第三季度的业绩指引**：英伟达明确表示，没有假设来自中国的任何数据中心计算收入。

![动画：H100、H20、H200 三箱芯片依次过美国出口和中国进口两道闸，最后指引里的中国收入翻成 0](images/01-chip-gates.gif)

对国内的 AI 公司来说，这意味着拿到英伟达高端芯片的渠道越来越窄，**国产 AI 芯片正在填补这个空缺**，比如华为昇腾、寒武纪、海光、百度昆仑芯、阿里平头哥等。它们在单卡性能和软件生态上和英伟达还有差距，但已经能支撑不少大模型的训练和推理任务了。

出口管制还带来了另一个问题：芯片走私。一些公司通过东南亚的空壳公司和数据中心，把受限的英伟达芯片转运到中国，美国和新加坡都在调查这类案件。这件事后来也和黄仁勋的辞职扯上了关系。

## 黄仁勋为什么辞职？

2026 年 11 月，英伟达经历了成立以来最大的一次管理层震荡。事情的经过大致是这样的：

- **10 月 29 日**：《纽约时报》报道，黄仁勋和新加坡芯片公司 Megaspeed 的一位女性高管关系密切，美国官员已经调查了一年多。Megaspeed 买过大量英伟达芯片，正在因为涉嫌帮助中国企业绕开出口管制而接受美国和新加坡的调查，美国情报部门怀疑这位高管是中国情报人员。
- **11 月 8 日**：黄仁勋给全体员工写信，承认自己对妻子不忠，向家人、员工、董事会和股东道歉。同一天，英伟达董事会宣布由独立董事组成委员会，请外部律师展开独立调查，并表示目前**没有理由认为国家安全或英伟达的商业机密受到了损害**。
- **11 月 11 日**：《纽约时报》又报道，黄仁勋和一位直接向他汇报的公司高管也有婚外关系，英伟达和当事人都没有回应。当天晚上，董事会接受了黄仁勋的辞职。
- **11 月 12 日**：英伟达正式公告，黄仁勋辞去总裁、CEO 和董事职务，立即生效，并且以后不会以任何身份为英伟达工作。首席财务官 Colette Kress 担任临时 CEO，同时继续兼任 CFO；董事会从内部和外部寻找正式的继任者；1993 年就加入董事会的 Harvey Jones 出任英伟达历史上第一位董事会主席。

![英伟达新闻中心发布的 CEO 交接公告](images/04-ceo-transition-release.jpg)
*图注：英伟达 2026 年 11 月 12 日发布的公告《NVIDIA Announces CEO Transition》（节选）。三条要点分别是：黄仁勋辞职；执行副总裁兼 CFO Colette Kress 被任命为临时 CEO；Harvey C. Jones 被任命为英伟达第一位董事会主席。公告里没有写辞职的原因。*

需要说明的是，关于间谍嫌疑和芯片走私的内容，**截止目前大部分还是媒体的报道和美国官员的说法**，没有经过公开的司法认定。黄仁勋已经同意在感恩节之前到美国国会做闭门说明，后续还要看董事会调查和美国司法部对 Megaspeed 调查的结果。

这件事对英伟达的影响，主要在下面几个方面：

- **股价**：消息发酵的这一周，英伟达股价累计下跌约 11%，市值蒸发约 5000 亿美元。
- **管理结构**：黄仁勋当了 33 年 CEO，管理风格非常扁平，据报道有大约 60 个人直接向他汇报。英伟达在此之前没有董事会主席、没有首席运营官，也没有公开的接班计划，**这次辞职暴露的正是这种高度依赖创始人的管理结构的风险**。
- **业务**：董事会表示，公司运营、客户承诺和产品路线图都会照常推进。从短期来看，Rubin 的量产和客户订单不太会因为换 CEO 而改变；但英伟达很多重大决策，比如押注 CUDA、收购 Mellanox、和 Groq 合作，都是黄仁勋本人拍板的，新的管理层能不能保持这种判断力和执行速度，还需要时间来验证。
- **出口管制**：这件事让美国国会更加关注英伟达芯片流向中国的问题，未来对华销售的政策可能会变得更严格。

## 常见的误会

**英伟达是做 AI 模型的公司吗？** 不完全是。英伟达也发布 Nemotron 这类开源模型，但主要目的是帮客户更好地使用它的芯片，而不是和 OpenAI、Anthropic 去抢用户。它的核心业务仍然是 AI 的**基础设施**：所有做大模型的公司，都要先找它买设备。

**只要有人做出更快的芯片，英伟达就完了？** 芯片性能只是入场券。客户真正在意的，是整套系统能不能稳定地跑起来、代码要改多少、出了问题有没有人支持，这些都是英伟达多年积累下来的优势。不过像前面提到的，几家超大客户已经有能力也有意愿去尝试别的方案，这个优势正在从“绝对领先”变成“相对领先”。

## 时效性提醒

英伟达的变化很快，下面这些内容最容易过时：

- **管理层**：正式 CEO 人选、董事会调查结论、国会说明会和美国司法部对 Megaspeed 的调查结果都还没有出来
- **财务数据**：上面的数据截止到 2027 财年第二季度，第三季度财报定于 2026 年 11 月 17 日发布
- **芯片平台**：大约一年一代，Rubin Ultra、Feynman 的具体规格以官方发布为准
- **出口管制**：美国对华芯片出口政策和中国的进口政策都在持续调整

**建议**：以英伟达官方公告和财报为准

- 英伟达投资者关系：https://investor.nvidia.com
- 英伟达新闻中心：https://nvidianews.nvidia.com

💬 **互动话题**：没有了黄仁勋的英伟达，你觉得还能保持现在的领先地位吗？

📖 **相关阅读**：

- [3分钟搞懂AI算力和GPU](../../04-advanced/07-compute-and-gpu/README.md) - GPU 为什么适合 AI、怎么看一张卡的参数，以及国产 AI 芯片
- [3分钟搞懂训练和推理](../../01-basics/05-training-and-inference/README.md) - 为什么英伟达的重心从训练转向了推理
- [3分钟搞懂OpenAI](../01-openai/README.md) - 英伟达最大的客户之一，也在和 AMD、博通合作做芯片
- [3分钟搞懂Google-AI](../03-google-ai/README.md) - TPU 是英伟达最有力的竞争对手之一
- [3分钟搞懂Anthropic](../02-anthropic/README.md) - 同时使用英伟达 GPU、谷歌 TPU 和亚马逊 Trainium 的 AI 公司
- [3分钟搞懂模型量化](../../04-advanced/11-quantization/README.md) - 显卡显存不够时，怎么把模型压小

**资料来源**：

- NVIDIA，Announces Financial Results for Second Quarter Fiscal 2027（2026-08-26）：https://mfn.se/all/a/nvidia/nvidia-announces-financial-results-for-second-quarter-fiscal-2027-0d0c3f31
- NVIDIA，Form 10-Q（截至 2026-07-26 的季度）：https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000075/nvda-20260726.htm
- NVIDIA，Form 8-K 及 CEO 交接公告（2026-11-12）：https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000082/nvidiaannouncesceotransiti.htm
- Global Data Center Hub，NVIDIA Posts $81.6 Billion Quarter And Splits Into Two Reporting Platforms：https://www.globaldatacenterhub.com/p/nvidia-posts-816-billion-quarter
- TechCrunch，The unfolding Jensen Huang scandal: a timeline（2026-11-12）：https://techcrunch.com/2026/11/12/nvidia-ceo-jensen-huangs-affair-with-alleged-chinese-spy-a-timeline/
- NBC News，Nvidia CEO Jensen Huang resigns after reports of affair and extramarital relationships（2026-11-12）：https://www.nbcnews.com/tech/tech-news/nvidia-ceo-jensen-huang-resigns-reports-extramarital-relationships-rcna608402
- Fortune，Nvidia's Jensen Huang resigns, CFO Colette Kress named interim CEO（2026-11-11）：https://fortune.com/2026/11/11/nvidia-oust-jensen-huang-spy-affairs/
- IT之家，英伟达黄仁勋承认出轨（2026-11-09）：https://m.ithome.com/html/1024565.htm
- Tom's Hardware，Nvidia confirms $20 billion Groq deal：https://www.tomshardware.com/tech-industry/semiconductors/nvidia-confirms-20-billion-groq-deal-to-bolster-ai-inference-dominance
- Tom's Hardware，Nvidia still hasn't sold any H200 AI GPUs to China：https://www.tomshardware.com/tech-industry/u-s-commerce-secretary-says-nvidia-still-hasnt-sold-any-h200-ai-gpus-to-china-chinese-government-is-blocking-imports-in-an-attempt-to-push-domestic-semiconductor-industry
- Fortune，Jensen Huang on OpenAI investment: never a commitment（2026-02-02）：https://fortune.com/2026/02/02/jensen-huang-nvidia-ceo-on-openai-investment-never-a-commitment/
- SiliconANGLE，Google and Meta reportedly strike new multibillion-dollar AI chip deal（2026-02-26）：https://siliconangle.com/2026/02/26/google-meta-reportedly-strike-new-multibillion-dollar-ai-chip-deal/
- Jon Peddie Research，NVIDIA GTC 2026 keynote：https://www.jonpeddie.com/news/nvidia-gtc-2026-keynote/
- NVIDIA，Financial Results for Fourth Quarter and Fiscal 2026（季度收入数据图使用）：https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Fourth-Quarter-and-Fiscal-2026/default.aspx
- NVIDIA 新闻中心，NVIDIA Kicks Off the Next Generation of AI With Rubin（Rubin 平台配图）：https://nvidianews.nvidia.com/news/rubin-platform-ai-supercomputer
- TechNews 科技新报，GTC 2026 晶片路线图（路线图配图）：https://technews.tw/2026/03/18/nvidia-gtc-2026-chips/
- NVIDIA 新闻中心，NVIDIA Announces CEO Transition（公告截图）：https://nvidianews.nvidia.com/news/nvidia-announces-ceo-transition

---

⬅️ 上一篇：[3分钟搞懂Midjourney](../08-midjourney/README.md) ｜ [📚 返回目录](../README.md) ｜ 下一篇：[3分钟搞懂中国AI公司版图](../10-china-ai-landscape/README.md) ➡️
