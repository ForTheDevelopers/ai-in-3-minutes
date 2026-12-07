# 3分钟搞懂Google AI

> ⭐入门 · 阅读时间 3分钟 · 更新于 2026-11-29
>
> Google 是少数从芯片、模型到用户入口全都自己有的 AI 公司。本文讲清它为什么起步慢了半拍、Gemini 4 的四个型号怎么区分、TPU 为什么开始卖给竞争对手，以及 AI 搜索给它的广告业务带来了什么压力。

## 一句话定义

**Google AI** = 从芯片、模型到用户入口全都自己有的 AI 巨头。它由三部分组成：**TPU**（Google 自研的 AI 芯片）、**Google DeepMind**（研发 Gemini 模型的团队），以及**搜索、安卓、YouTube、Gmail 这些产品**（负责把 AI 送到几十亿用户手里）。

我们可以把它想象成一家自己种粮、自己做菜、还开着全城最多门店的餐饮集团：种粮的是 TPU 芯片，做菜的是 DeepMind，门店就是搜索、安卓手机和 Gmail。OpenAI 的菜做得很早也很好，但粮食（算力）主要靠从英伟达买、找云厂商租；而 Google 的每个环节都在自己手里，所以成本能压得更低，新菜也能直接端进几十亿人每天都会去的门店。

到了 2026 年，这家餐饮集团还多了一个变化：它开始把自己种的粮卖给别的餐馆。Anthropic、苹果这些在 AI 上和它竞争的公司，现在都在用 Google 的 TPU 训练模型。

![Google AI 三块拼图：TPU 芯片、DeepMind 模型、用户入口](images/01-framework-three-pieces.jpg)

## 发明了 Transformer，却被 ChatGPT 抢了先

现在主流的大模型，底层几乎都是 Transformer 架构，而这个架构就是 Google 的研究员在 2017 年的论文《Attention Is All You Need》里提出来的。Google 在 AI 上的家底一直很厚：

- **2014 年**：收购 DeepMind，后来做出了 AlphaGo（2016 年击败李世石）
- **2016 年**：对外公开 TPU，一种专门给 AI 计算设计的芯片
- **2017 年**：提出 Transformer 架构
- **2018 年**：发布 BERT，当时让整个 NLP（自然语言处理）领域都换了一套做法

但技术领先，并不等于产品领先。2022 年 11 月 ChatGPT 发布后迅速爆火，而 Google 自己的对话模型一直留在实验室里，没有大规模推出。原因主要有三个：担心 AI 回答出错影响品牌、担心 AI 直接给出答案会冲击搜索广告收入，以及大公司内部的决策流程比较慢。

ChatGPT 火了之后，Google 内部拉响了“红色警报”（Code Red），然后开始全力追赶：

- **2023 年 3 月**：仓促推出聊天机器人 Bard，口碑一般
- **2023 年 4 月**：把 Google Brain 和 DeepMind 合并成 Google DeepMind，由 DeepMind 创始人 Demis Hassabis 带队
- **2024 年 2 月**：Bard 改名为 Gemini，产品和模型统一成一个品牌
- **2025 年 11 月**：Gemini 3 Pro 发布，口碑开始反转，Google 重新回到第一梯队
- **2026 年 9 月到 11 月**：第四代 Gemini 4 的四个型号陆续推出

顺带一提，Hassabis 和同事 John Jumper 因为 AlphaFold（预测蛋白质结构的 AI）获得了 2024 年诺贝尔化学奖，这也说明 Google 落后的是把技术做成产品的速度，而不是科研能力。

![Google AI 时间线：从发明 Transformer 到 Gemini 3 重回第一梯队](images/02-timeline-lead-then-catchup.jpg)

## Gemini 4 不再分 Pro 和 Flash，改用了四个元素名

在 Gemini 3 这一代，记住两档就够了：**Pro** 是能力最强的旗舰版，**Flash** 是速度快、价格低的主力版。2026 年 5 月 Google I/O 上宣布的 Gemini 3.5 Pro 一直没有正式发布，所以 3 代的 Pro 停在了 2 月的 3.1 Pro，Flash 则几乎每个月更新一次，一直更新到了 9 月的 3.8 Flash。

到了 Gemini 4，Google 换了一套命名方式，四个型号都用化学元素来命名，在两个月里陆续推出：

- **9 月 30 日**：Argon（氩）发布，但只开放给参加 Google 网络安全合作计划的防御机构。Google 的解释是它的网络安全能力很强，需要分阶段开放
- **10 月 13 日**：Argon 对所有开发者和 Gemini App 的付费用户开放
- **10 月 28 日**：能力最强的 Carbon（碳）发布，同样先给网络安全机构使用，11 月 10 日全面开放
- **11 月 12 日、18 日**：Hydrogen（氢）和 Neon（氖）先后发布

需要注意的是，**元素名本身是看不出高低的**。如果按元素周期表的顺序来排，是氢（1 号）、碳（6 号）、氖（10 号）、氩（18 号），但 Google 称能力最强的是碳。所以选型号要看 Google 给每一款的定位：

| 型号 | Google 给的定位 | API 价格（每百万 token，输入 / 输出） | Gemini App 里谁能用 |
|---|---|---|---|
| **Carbon** | 能力最强的推理模型，适合最难的长周期项目和深度研究 | 2 / 10 美元，12 月 1 日起涨到 4 / 20 美元 | AI Ultra |
| **Neon** | 主打快速把整个任务做完，适合复杂编程、知识工作和科研 | 3 / 15 美元 | AI Pro、AI Ultra |
| **Hydrogen** | 速度快、价格低，适合日常编程和 Agent 任务 | 1.5 / 7.5 美元，有免费额度 | 免费用户也能用 |
| **Argon** | 最早推出的一款，能力接近 Carbon，但回答更快，每轮消耗的 token 更少 | 和 Carbon 相同 | 推出时开放给 AI Pro、AI Ultra |

四个型号的上下文窗口都是 100 万 token，知识截止时间是 2026 年 3 月。11 月 18 日 Google 发布的官方对比图里，只列了 Carbon、Neon、Hydrogen 三款，Argon 目前在 API 里还能继续调用。

![Google 官方发布的 Gemini 4 Carbon、Neon、Hydrogen 三款模型对比图](images/06-gemini4-models-comparison.jpg)
*图注：Google 在 2026 年 11 月 18 日 Gemini 4 Neon 发布文章里给出的对比图。从上到下依次是：适合做什么（Best For）、综合能力分数（Artificial Analysis Index）、API 价格（每百万 token 输入 / 输出）、可选的思考档位、速度（火箭越多越快）、哪些订阅套餐能用，以及在哪些产品里可以用。Carbon 的 4 / 20 美元是 12 月 1 日之后的价格，11 月 30 日前是 2 / 10 美元的优惠价。*

从这张图里能看出一点：**“最强”的标签和实际跑分并不完全对应**。Google 称 Carbon 是能力最强的推理模型，但在第三方的 Artificial Analysis 综合指数上，Neon 是 61 分，反而比 Carbon 的 60 分高 1 分，而且速度更快；从 12 月 1 日起，Neon 的单价也比 Carbon 低。Google 给出的数据还显示，在高思考档位下，Neon 完成同一个任务的成本比 Carbon 低 32%，因为它用更少的 token 就能把活干完。所以对大部分付费用户和开发者来说，Neon 可能才是最常用的那一款，Carbon 更适合那些需要长时间推理的难题。真正要比较的，是完成一个任务总共花了多少钱、效果怎么样，最好拿自己的任务实际测一下。

Gemini 3 这一代也没有退场。3.8 Flash 的价格是每百万 token 输入 0.75 美元、输出 3.75 美元，比 Hydrogen 还便宜一半，对成本敏感的批量任务仍然很合适。不过上面这几个价格大多是推出时的优惠价：Argon 和 Carbon 从 12 月 1 日起翻倍，3.8 Flash 从 2027 年 1 月 1 日起也会翻倍。

如果你的项目还在用 Gemini 2.5，也要尽快处理：Google 已经宣布 2.5 Pro 和 2.5 Flash 停止更新，从 12 月 1 日起，调用它们的请求会被自动转到 3.8 Flash 和 3.5 Flash-Lite 上，模型换了，输出的风格和效果也可能会变，最好提前做一遍测试。

各个模型具体怎么选、订阅套餐怎么买，可以看《3分钟搞懂Gemini》。

## 多模态一直是 Gemini 的强项

Gemini 最大的技术特点是**原生多模态**，也就是从训练一开始就把文字、图片、音频、视频放在一起学，而不是先做一个文字模型，再“外挂”看图的能力。所以它在看视频、读图表这类任务上一直是强项，Gemini 4 的四个型号也都能直接读取文字、图片、视频、音频和 PDF。

围绕这个能力，Google 还有一整套生成类的产品：

- **Nano Banana**：图片生成和修图，2025 年在社交媒体上火过一轮，2026 年 10 月更新到了 2.1 版
- **Veo**：视频生成
- **Gemini Omni**：2026 年 I/O 发布，能同时理解文字、图片、音频、视频，并且直接生成视频
- **Lyria**：音乐生成
- **Genie 4**：世界模型，能生成可以实时交互的虚拟场景，11 月开放给开发者调用
- **Gemma**：开源的小模型，2026 年 4 月发布了 Gemma 4，可以下载到自己的电脑或服务器上运行

## TPU：从自己用，到卖给竞争对手

大部分 AI 公司训练模型都得买英伟达的 GPU，而 Google 从 2015 年起就在用自己设计的 TPU。2026 年 4 月发布的第八代分成了两款：TPU 8t 用于训练，TPU 8i 用于推理。按 Google Cloud CEO Thomas Kurian 的说法，和上一代相比，8t 的训练性能最高提升到 2.7 倍，8i 的推理性价比提升了 80%。

过去 TPU 主要是 Google 自己用，外部客户只能在 Google Cloud 上租。现在情况变了：

- **用的公司越来越多**：截止 2026 年 10 月，已经有将近 100 家客户在使用 TPU
- **大客户里有竞争对手**：Anthropic 在 2025 年 10 月签下了最多使用 100 万颗 TPU 的协议；苹果也在用最新一代 TPU 预训练自己的基础模型
- **开始卖整套硬件**：除了在云上出租，Google 也开始把 TPU 整套系统卖给客户，并且和甲骨文等公司合作，把 TPU 系统部署到 Google 以外的数据中心

这也带动了 Google Cloud 的高速增长。我们来看一下最近两个季度的数据：

| 季度 | Google Cloud 收入 | 同比增长 |
|---|---|---|
| 2026 年第二季度 | 248 亿美元 | 82% |
| 2026 年第三季度 | 307 亿美元 | 103% |

第三季度 Google Cloud 的经营利润是 111 亿美元，利润率从一年前的 23.7% 提高到了 36.2%。为了满足算力需求，Alphabet 当季的资本支出也达到了 514 亿美元，大部分花在了服务器和网络设备上。

对整个行业来说，这意味着在英伟达 GPU 之外，AI 公司有了另一个规模足够大的算力来源；对 Google 自己来说，它卖的不只是模型，还有造模型用的芯片。

## 竞争对手，也是 Google 的客户

把上面的信息放在一起看，会发现 Google 和几家主要对手的关系很复杂：

- **Anthropic**：Claude 和 Gemini 在模型上直接竞争，但 Google 累计投资了 Anthropic 30 亿美元左右，又给它提供 TPU 算力。根据 Anthropic 的招股书，它到 2033 年要向 Google 采购至少 1145 亿美元的算力，企业客户还可以在 Google Cloud 上直接购买 Claude
- **苹果**：2026 年 9 月上线的 iOS 27，新版 Siri 背后用的是 Gemini 模型；同时苹果自己的基础模型，也在用 Google 的 TPU 训练

所以 Google 的处境是：**Gemini 赢了，它赚模型和产品的钱；对手赢了，它也能从算力和云服务上赚钱。** 这是 OpenAI 和 Anthropic 都没有的位置，它们只能靠自己的模型取胜。当然，这种关系也有不稳定的地方，一旦对手的算力来源更加分散，或者自己造出了芯片，这部分收入就会受到影响。

## 入口：把 AI 放进用户本来就在用的地方

模型和芯片之外，Google 还有一个别人很难追上的东西：用户本来就在它的产品里。

- **搜索**：AI 概览（AI Overviews）和 AI 模式（AI Mode）已经合并成同一套搜索体验，二季度 AI 模式的月活超过 10 亿。三季度，搜索查询量的同比增速是近 5 年来最高的，AI 模式里的提问平均是传统搜索的 3 倍长，每 5 次里就有 1 次用到了语音、图片或文档
- **Gemini App**：三季度月活超过 10 亿（二季度是 9.5 亿），Sundar Pichai 称它是 Google 历史上增长最快的产品
- **安卓**：从 2026 年 9 月起，安卓手机上的 Google Assistant 正在逐步被 Gemini 替换
- **苹果**：iOS 27 的新版 Siri 背后用的是 Gemini
- **办公**：Gmail、Docs、Sheets 等 Workspace 产品都已经内置了 Gemini；面向企业的 Gemini Enterprise，已经有接近 90% 的《财富》100 强公司在用
- **编程**：Google 的 AI 编程工具 Antigravity，二季度周活超过 240 万，AI Ultra 用户可以在里面直接使用 Gemini 4

开发者这边的用量也在快速上涨：三季度，Google 自家模型 API 每分钟处理的 token 接近 320 亿个，比上个季度多了 40%，是一年前的 4 倍多。

![Alphabet 2026 年第三季度财报要点图](images/05-alphabet-q3-2026-highlights.jpg)
*图注：Google 官方博客发布的 Alphabet 2026 年第三季度财报要点。从左到右依次是：Alphabet 总收入同比增长 25%，约 1280 亿美元；搜索广告收入同比增长 12%，搜索查询量增速是 5 年来最快；Google Cloud 收入同比增长 103%；Gemini App 月活超过 10 亿；自家模型每分钟处理约 320 亿 token，比上季度增长 40%；YouTube Music 和 Premium 订阅用户 1.5 亿（含试用）。*

这就是 Google 的打法：**不需要说服用户去下载一个新 App，而是把 AI 放进用户每天本来就在用的地方。** 对普通用户来说，你可能还没专门打开过 Gemini，但在搜索结果顶部看到的 AI 回答，其实就已经在用它了。

## 最大的难题，还是搜索广告

当 AI 直接给出答案之后，用户点开网页链接的次数就会变少，而搜索广告恰恰是 Google 最赚钱的业务。这也是它当年不敢推出聊天机器人的原因之一。

从目前的财报来看，搜索收入还在增长，但增速有所放缓：2026 年第二季度，搜索业务收入同比增长 17%；到了第三季度，搜索及其他业务收入是 633 亿美元，同比增长降到了 12%。

Google 的解释是，去年同期搜索收入本来就涨得很快，基数比较高，并且提醒第四季度的增速还会受到这个因素的影响。所以单看这两个季度，还不能说明 AI 已经在削弱搜索广告。

Google 的应对办法是把广告也放进 AI 里：AI 概览和 AI 模式里的广告正在扩展到更多国家，美国还在测试多轮对话里的广告。**AI 回答里的广告，能不能赚到和传统搜索结果页一样多的钱，目前还没有答案，还需要再观察几个季度的数据。**

## Google、OpenAI、Anthropic 有什么不同？

| 维度 | Google（Gemini） | OpenAI（GPT） | Anthropic（Claude） |
|------|------------------|---------------|---------------------|
| 当前旗舰 | Gemini 4 Carbon、Neon | GPT-6.2 Astra（2026 年 11 月发布） | Claude Fable 5.2、Opus 5.5 |
| 最大优势 | 芯片、模型、入口全都自己有 | 用户心智最强，ChatGPT 几乎是 AI 的代名词 | 编程和企业级 Agent 口碑好 |
| 算力来源 | 自研 TPU 为主，还对外出售 | 主要依赖英伟达 GPU 和合作伙伴的云 | 同时用 Google TPU、AWS 芯片和英伟达 GPU |
| 用户触达 | 搜索、安卓、YouTube、iPhone 的 Siri | ChatGPT App 为主 | 偏开发者和企业 |
| 开源 | Gemma 系列持续更新 | 2025 年发布过开源权重模型 gpt-oss | 不开源模型 |
| 国内可用 | 不可用 | 不可用 | 不可用 |

从这张表可以看出，三家的模型能力已经很接近，真正的差别在于模型之外的东西：Google 赢在基础设施和分发渠道，OpenAI 赢在品牌和先发优势，Anthropic 则在开发者和企业市场站稳了脚。而 Google 还多了一层身份，它同时也是 Anthropic 的算力供应商和投资方。

## 国内能用吗？

需要说明的是，Gemini App、Google 搜索的 AI 功能、Google AI Studio 和 Gemini API 目前都**不对中国大陆用户提供服务**，Hydrogen 的免费额度在国内也用不了。如果你在国内，想找功能类似的产品，可以看看这些：

- **对话助手**：豆包、千问、DeepSeek、Kimi、智谱、腾讯元宝
- **AI 搜索**：秘塔 AI 搜索，以及各家对话助手自带的联网搜索
- **开源模型**：Gemma 是开源的，下载后可以在本地运行，不依赖 Google 的在线服务；国内同类的开源模型还有千问（Qwen）、DeepSeek 等

## 时效性提醒

Google 的 AI 业务更新得很快，下面这些内容最容易过时：

- **模型和价格**：Gemini 4 的四个型号都是最近两个月才推出的，Argon、Carbon 从 12 月 1 日起涨价，3.8 Flash 从 2027 年 1 月 1 日起涨价；Gemini 3.5 Pro 是否还会发布，官方也没有明确说法
- **套餐权限**：Gemini App 里每个套餐能用哪些型号，不同国家和地区可能不一样，以订阅页面显示的为准
- **用户和财务数据**：来自 Alphabet 的季度财报，各家公司的统计口径不同（比如月活和周活），不能直接横向比较
- **安卓替换进度**：安卓上 Gemini 替换 Google Assistant 是分批推送的，不同机型、地区到达的时间不一样

**建议**：以官网和官方博客的最新公告为准

- Gemini：https://gemini.google.com
- Google DeepMind：https://deepmind.google
- Gemini API 更新日志：https://ai.google.dev/gemini-api/docs/changelog

💬 **互动话题**：你平时遇到问题，第一反应是去搜索引擎搜，还是直接问 AI？

📖 **相关阅读**：

- [3分钟搞懂Gemini](../../03-models/03-gemini/README.md) - Gemini 各个模型怎么选、订阅和 API 价格
- [3分钟搞懂OpenAI](../01-openai/README.md) - Google 最主要的竞争对手
- [3分钟搞懂Anthropic](../02-anthropic/README.md) - TPU 的大客户，也是竞争对手
- [3分钟搞懂英伟达](../09-nvidia/README.md) - TPU 要挑战的对象
- [3分钟搞懂Transformer](../../01-basics/03-transformer/README.md) - Google 最重要的技术贡献
- [3分钟搞懂多模态AI](../../04-advanced/03-multimodal-ai/README.md) - Gemini 的核心能力

**资料来源**：

- Alphabet 2026 年第三季度财报，Sundar Pichai 发言：https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q3-2026/
- Alphabet 2026 年第三季度电话会实录（2026-10-28）：https://www.fool.com/earnings/call-transcripts/2026/10/29/alphabet-googl-q3-2026-earnings-call-transcript/
- Alphabet 2026 年第二季度财报，Sundar Pichai 发言：https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q2-2026/
- CNBC，Alphabet 二季度财报：https://www.cnbc.com/2026/07/22/google-earnings-q2-goog-live-updates.html
- Gemini API 更新日志：https://ai.google.dev/gemini-api/docs/changelog
- Gemini API 价格页：https://ai.google.dev/gemini-api/docs/pricing
- Gemini 4 Carbon / Argon / Neon / Hydrogen 模型文档：https://ai.google.dev/gemini-api/docs/models/gemini-4-carbon
- Gemini 4 Argon 模型卡：https://deepmind.google/models/model-cards/gemini-4-argon/
- Google，Gemini 4 Argon 限量发布（2026-09-30）：https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/
- Google，Gemini 4 Argon 全面开放（2026-10-13）：https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-argon/
- Google，Gemini 4 模型的安全发布（2026-10-13）：https://blog.google/innovation-and-ai/technology/safety-security/gemini-4-model-safety-security/
- Google，Gemini 4 Neon 发布（2026-11-18，文中 Gemini 4 对比图出处）：https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/
- Alphabet 第三季度财报要点图出处：https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q3-2026/
- Let's Data Science，OpenAI 发布 GPT-6.2 Astra 和 GPT-6.2 Sol（2026-11-17）：https://letsdatascience.com/news/openai-launches-gpt-62-astra-frontier-model-and-gpt-62-sol-ccad09ba
- Google AI 订阅套餐：https://gemini.google/subscriptions/
- TechCrunch，Gemini 3.6 Flash 发布及 3.5 Pro 延期：https://techcrunch.com/2026/07/21/google-releases-three-new-gemini-models-but-no-3-5-pro/
- Engadget，iOS 27 与 Gemini 版 Siri：https://engadget.com/2254005/ios-27-with-siri-ai-will-be-available-on-september-14
- Engadget，Google I/O 2026 发布汇总：https://engadget.com/2176896/everything-google-announced-io-2026-gemini-omni-spark
- Anthropic，扩大使用 Google Cloud TPU 的公告（2025 年 10 月）：https://www.anthropic.com/news/expanding-our-use-of-google-cloud-tpus-and-services
- Anthropic, PBC，Form S-1 招股书：https://www.sec.gov/Archives/edgar/data/0002130357/000162828026067168/anthropicpbc-sx1.htm

---

⬅️ 上一篇：[3分钟搞懂Anthropic](../02-anthropic/README.md) ｜ [📚 返回目录](../README.md) ｜ 下一篇：[3分钟搞懂Meta AI](../04-meta-ai/README.md) ➡️
