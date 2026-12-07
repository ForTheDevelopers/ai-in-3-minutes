# 3分钟搞懂GPT系列

> ⭐入门 · 阅读时间 3分钟 · 更新于 2026-11-02
>
> GPT 已经不按 3.5、4、5 这样排了：版本号代表第几代，Astra、Sol、Terra、Luna 代表档位。本文讲清 GPT 和 ChatGPT 的区别、几次关键升级、四个档位怎么选，以及各套餐和 API 的真实价格。

## 一句话定义

**GPT 系列** = OpenAI 开发的一系列大语言模型，负责读懂你输入的文字、图片，再生成回答、代码和文档。我们平时用的 ChatGPT，是 OpenAI 基于这些模型做出来的产品。

截止 2026 年 11 月，GPT 已经发展到第六代。和以前不同的是，现在的 GPT 不再只是一个模型，而是按能力和价格分成了好几个档位：最强的 **Astra**、主力的 **Sol**、均衡的 **Terra**、便宜快速的 **Luna**。所以现在问「我该用哪个 GPT」，先要看的不是版本号，而是档位。

## GPT、ChatGPT、API 是三样东西

很多人会把这三个词混着用，其实它们是三个层次：

| | 是什么 | 谁在用 | 怎么收费 |
|---|---|---|---|
| **GPT** | 模型本身 | 被产品和程序调用 | 不单独卖 |
| **ChatGPT** | OpenAI 自己做的应用（网页、App、桌面端） | 普通用户 | 按月订阅 |
| **OpenAI API** | 开放给开发者调用模型的接口 | 开发者、企业 | 按 token 用量付费 |

GPT 的全称是 Generative Pre-trained Transformer，三个词分别说明了它的特点：

- **Generative**（生成式），能写出新内容，而不只是做分类；

- **Pre-trained**（预训练），先用海量文本学会语言规律，再针对具体任务调整；

- **Transformer**，它底层用的是 Transformer 架构。

需要注意的是，ChatGPT 订阅和 API 是分开计费的。你买了 ChatGPT Plus，并不能拿它去调用 API；反过来，API 充了钱，也不能用来抵扣 ChatGPT 会员。

![GPT 是模型本身，ChatGPT 和 OpenAI API 是用它的两种方式，分开计费](images/03-framework-gpt-chatgpt-api.jpg)

## 从 GPT-1 到 GPT-6，真正实质性改变的几次升级

GPT 的版本号很多，但真正实质性改变的升级其实只有几次：

| 时间 | 版本 | 改变了什么 |
|---|---|---|
| 2018 年 6 月 | GPT-1 | 1.17 亿参数，验证了「先预训练再微调」这条路可行 |
| 2020 年 5 月 | GPT-3 | 1750 亿参数，第一次不用专门训练，只靠几个例子就能完成新任务 |
| 2022 年 11 月 | ChatGPT（GPT-3.5） | 模型学会了按对话的方式回答，AI 第一次被大众广泛使用 |
| 2023 年 3 月 | GPT-4 | 能看懂图片，推理能力大幅提升；从这一代开始，OpenAI 不再公布参数量 |
| 2024 年 5 月 | GPT-4o | 文字、图片、语音放进同一个模型，语音对话的延迟接近真人 |
| 2024 年 9 月 | o1 | 回答前先「想一会儿」，用更多思考时间换取更好的数学和编程能力，也就是后来常说的推理模型 |
| 2025 年 8 月 | GPT-5 | 把普通模型和推理模型合并成一个，由系统自动判断这个问题要不要深度思考 |
| 2026 年 3 月 | GPT-5.4 | 原生支持操作电脑，API 上下文扩展到 100 万 token |
| 2026 年 7 月 | GPT-5.6 | 第一次按 Sol、Terra、Luna 三个档位发布 |
| 2026 年 9 月 | GPT-6 | 旗舰 Astra 在 9 月 3 日发布，Sol 和 Luna 在 9 月 22 日跟进 |

中间还有不少小版本，比如 2025 年 11 月的 GPT-5.1、12 月的 GPT-5.2，以及 2026 年 2 月的 GPT-5.3、4 月的 GPT-5.5。这一年多里，OpenAI 平均一两个月就会更新一次版本，**所以如果你在网上看到一篇半年前的 GPT 教程，里面提到的模型很可能已经下线了。**

![GPT 的几次关键转折：从 2018 年的 GPT-1 到 2026 年分成四档的 GPT-6](images/04-timeline-gpt-turning-points.jpg)

另外，OpenAI 在 2025 年 8 月还发布过两个开放权重的模型 gpt-oss-120b 和 gpt-oss-20b，这是它从 GPT-2 之后第一次公开模型权重。开放权重的意思是可以下载到自己的服务器上运行，适合对数据隐私要求高、不方便把数据传到云端的场景。

## 版本号代表第几代，名字代表档位

从 GPT-5.6 开始，OpenAI 换了一套命名方式：**版本号**（5.6、6、6.1）表示是第几代模型，**名字**（Astra、Sol、Terra、Luna）表示同一代里的哪个档位。截止目前，最新一代的四个档位是这样的：

| 档位 | 当前最新版本 | 定位 | API 价格（每百万 token，输入 / 输出） |
|---|---|---|---|
| **Astra** | GPT-6 Astra | 最强的旗舰，处理最难、最长的任务 | 10 美元 / 50 美元 |
| **Sol** | GPT-6.1 Sol | 主力档，适合写代码、Agent 任务 | 2 美元 / 10 美元 |
| **Terra** | GPT-6.1 Terra | 均衡档，介于 Sol 和 Luna 之间 | 1 美元 / 5 美元 |
| **Luna** | GPT-6 Luna | 便宜快速，适合摘要、提取信息、简单问答 | 0.1 美元 / 0.5 美元 |

有两个细节值得注意：

- **不同档位的版本号不一定同步**。GPT-6 这一代刚发布时只有 Astra、Sol、Luna，没有 Terra；Terra 直到 10 月 26 日才随 GPT-6.1 推出。Sol 也已经更新到了 6.1，而 Astra 和 Luna 还停留在 6。所以比较两个模型时，先看它们是不是同一个档位，再看版本号。
- **最贵和最便宜之间差了 100 倍**。同样处理一百万 token 的输入，Astra 要 10 美元，Luna 只要 0.1 美元。按 OpenAI 自己的测试，GPT-6.1 Terra 在电脑操作类的测试上能和 Astra 持平，但单价只有 Astra 的十分之一，**大部分日常任务其实用不到最贵的档位。**

![GPT 的四个档位：输入价格从 Luna 的 0.1 美元到 Astra 的 10 美元，相差 100 倍](images/05-infographic-four-tiers-price.jpg)

最新的几个模型上下文窗口都在 105 万 token 左右，单次最多输出 12.8 万 token，差不多能一次放下一两部长篇小说。

## ChatGPT 里用的是哪个模型？

如果你是通过 ChatGPT 使用 GPT，那你能用到哪个档位，取决于你开的是哪种套餐（以下是美国定价）：

| 套餐 | 价格 | 日常对话默认用的模型 | 说明 |
|---|---|---|---|
| **Free** | 0 美元 | GPT-6 Luna | 有用量限制，在美国会显示广告 |
| **Go** | 8 美元 / 月 | GPT-6 Luna | 用量比免费版多，同样会显示广告，部分地区按当地价格收费 |
| **Plus** | 20 美元 / 月 | GPT-6 Sol | 无广告；Astra 只能在 ChatGPT Work 和 Codex 里用 |
| **Pro** | 100 / 200 / 500 美元 / 月 | GPT-6 Sol，可以切换到基于 Astra 的 GPT-6 Pro | 三档的区别主要是用量，500 美元档额外提供更快的处理速度 |
| **Business** | 每人 25 美元 / 月（按年付每人 20 美元） | GPT-6 Sol | 团队版，至少 2 个席位 |

表格里提到的 Work 和 Codex，要从 ChatGPT 的新版桌面端说起。2026 年 7 月，OpenAI 推出了新版 ChatGPT 桌面端，把原来独立的 Codex 应用合并了进来，老版桌面端改名为 ChatGPT Classic，会在 2027 年 1 月 30 日停用。新版桌面端里目前有三块功能：

- **Chat**：日常一问一答，也就是大家最熟悉的聊天界面。
- **Work**：和新版桌面端一起推出的 Agent 模式，可以连接邮箱、网盘、Slack、日历这些工具，连续工作几个小时，最后直接交付文档、表格、PPT 或网页。它和 Chat 在同一个 ChatGPT 页面里，通过开关切换。
- **Codex**：面向写代码的 Agent，可以读代码仓库、改代码、跑测试，在桌面端里通过侧边栏单独进入。

这个结构也一直还在不断调整。按 OpenAI 11 月初发给用户的邮件，Chat 和 Work 接下来会合并成一个界面，先在一小部分用户里测试，再逐步全面开放；Codex 仍然会作为桌面端里的独立部分保留。另外，ChatGPT 和 Codex 原本各自计算的用量上限，也会改成共用同一份额度。

最新的 GPT-6.1 Sol 和 Terra 目前也只在 Work 和 Codex 里提供，日常对话里还用不到。**所以同样是 Plus 用户，在聊天界面和在 Codex 里用到的可能并不是同一个模型。**

如何选 GPT 套餐：偶尔用用，免费版就够了；每天都用、想要更强的模型，可以开 Plus；如果你重度使用 Work 或 Codex，经常碰到用量上限，再考虑 Pro。

## 开发者用 API，先算清楚账

对开发者来说，选模型其实就是在效果和成本之间做取舍。下面是 OpenAI 官方价格页上几个主流模型的标准价格（每百万 token）：

| 模型 | 输入 | 缓存命中的输入 | 输出 |
|---|---|---|---|
| gpt-6-astra | 10 美元 | 1 美元 | 50 美元 |
| gpt-6.1-sol | 2 美元 | 0.1 美元 | 10 美元 |
| gpt-6.1-terra | 1 美元 | 0.05 美元 | 5 美元 |
| gpt-6-luna | 0.1 美元 | 0.01 美元 | 0.5 美元 |

我们拿一个实际场景来算一笔账：假设要给 1 万篇文档写摘要，每篇输入 2000 token、输出 500 token，总共是 2000 万 token 的输入和 500 万 token 的输出。

- 用 **GPT-6.1 Terra**：输入 20 美元 + 输出 25 美元 = 45 美元
- 用 **GPT-6 Luna**：输入 2 美元 + 输出 2.5 美元 = 4.5 美元
- 用 **GPT-6 Astra**：输入 200 美元 + 输出 250 美元 = 450 美元

同一件事，成本从三十多元人民币到三千多元人民币不等。摘要这种目标明确的任务，Luna 一般就能胜任，没有必要用 Astra。

![动画：同样处理 1 万篇文档，旋钮从 Luna 拨到 Astra，小票从 4.5 美元拉长到 450 美元](images/01-receipt-bill.gif)

另外还有几个省钱的办法：

- **用 Batch 接口**：不着急要结果的任务，提交到批量接口，价格直接打五折，一般在 24 小时内返回。
- **用好提示词缓存**：每次请求开头相同的部分（比如系统提示词、工具说明）如果命中缓存，输入价格只有原价的一成左右，Terra 甚至只有 5%。
- **控制输入长度**：单次输入超过 27.2 万 token 后，按长上下文计价，输入价格翻倍，输出价格变成原来的 1.5 倍。

如果你的项目里还在用老模型，也要注意下线时间：GPT-3.5 Turbo 和 GPT-4 Turbo 已经在 2026 年 10 月 23 日从 API 下线；GPT-5 系列和 o3 会在 2026 年 12 月 11 日下线；GPT-4o、GPT-4.1 的剩余版本会在 2027 年 1 月 14 日下线，官方推荐的替代模型是 GPT-6 Luna。**建议提前迁移并重新测试一遍效果**，不要等到接口报错了才发现。

## GPT 最强，也不是每项都是第一

GPT-6 Astra 发布时，OpenAI 公布了不少亮眼的成绩，比如操作电脑的 OSWorld 2.0 测试得分 72.6%，高于上一代 GPT-5.6 Sol 的 65.7%。在专门测试 AI 学习新事物能力的 ARC-AGI-3 上，ARC Prize 用统一的标准方式测出的成绩是 62.7%，这在当时已经是很大的突破。

但这些成绩大多是 OpenAI 自己测的，看分数的同时有两点要注意：

- **测试方式会影响分数**。同样是 ARC-AGI-3，换成 OpenAI 提供的测试方式，分数能到 99.9%，和标准方式差了将近 40 个百分点，因为两种方式下模型能保留的推理过程不一样。
- **不同测试的排名不一样**。在允许使用工具的「人类最后的考试」（Humanity's Last Exam）上，Astra 得分 57.2%，低于 Anthropic 的 Claude Fable 5.1 的 65.0%。每家模型都有自己更擅长的方向，**最好的办法是拿你自己的真实任务去试一下。**

![ARC-AGI-3 排行榜：GPT-6 Astra 在标准测试方式下最高 62.7%，换成 OpenAI 提供的测试方式后接近 100%](images/02-arc-agi-3-leaderboard-astra.jpg)
*图注：ARC Prize 公布的 ARC-AGI-3 排行榜，横轴是跑完一轮测试的成本（美元，对数刻度），纵轴是得分。中间的黄色折线是 GPT-6 Astra 在标准测试方式下的成绩，最高 62.7%；右上角的 Provider Adapter 是换成 OpenAI 提供的测试方式后的成绩，接近 100%。同一个模型，两种测试方式的分数差了将近 40 个百分点。数据截至 2026 年 9 月。*

## 用 GPT 时要注意什么？

- **它还是会出错**。按 OpenAI 的内部测试，GPT-6 Sol 在事实类问题上的错误比上一代少了一半左右，但并没有降到零。尤其是涉及到数字、法律、医疗这类问题时，一定要自己再核对一遍。
- **模型知识有截止时间**。模型本身只知道训练数据里的内容，想知道最近发生的事，需要开启联网搜索。联网的其实是 ChatGPT 这个产品，而不是模型本身变聪明了。
- **安全相关的请求会被限制**。按 OpenAI 自己的安全评估框架，GPT-6 Astra 的网络安全能力已经达到最高的「Critical」级别，所以它可以帮你做代码安全审查、修漏洞，但会拒绝编写攻击代码。正常的安全工作偶尔也会被拦下来，需要你手动确认。
- **国内无法直接使用**。OpenAI 的服务目前不对中国内地开放，ChatGPT 和 API 都无法直接注册使用。

## 国内能用的同类产品

如果你在国内，可以用下面这些产品，日常写作、编程、问答基本都能覆盖：

| 公司 | 产品 | 特点 | 访问地址 |
|---|---|---|---|
| 字节跳动 | 豆包 | 用户量大，App 功能全，免费 | doubao.com |
| 深度求索 | DeepSeek | 推理和编程强，模型开源，API 便宜 | chat.deepseek.com |
| 阿里 | 千问 | 多模态能力强，模型开源，和阿里系应用打通 | qianwen.com |
| 腾讯 | 元宝 | 接入了混元和 DeepSeek，和微信生态打通 | yuanbao.tencent.com |
| 月之暗面 | Kimi | 长文本、深度研究 | kimi.com |
| 智谱 | 智谱清言 | GLM 系列模型，对开发者友好 | chatglm.cn |

这些产品的 API 大多兼容 OpenAI 的接口格式，**所以按 OpenAI 写的代码，一般改一下接口地址和模型名就能切换过去。**

## 时效性提醒

GPT 系列是变化最快的模型之一，下面这些内容最容易过时：

- **模型版本**：OpenAI 基本一两个月就会更新一次，Astra 和 Luna 也可能很快升级到 6.1
- **ChatGPT 的产品形态**：Chat 和 Work 正在合并，桌面端的入口划分可能很快会变
- **ChatGPT 默认模型和套餐**：不同套餐能用的模型、用量上限经常调整，Pro 套餐在 10 月底刚调整过一次用量
- **API 价格和下线时间**：以 OpenAI 官方的价格页和下线公告为准

**建议**：使用前先去 OpenAI 官网的价格页和更新日志确认一下。

💬 **互动话题**：你现在主要用 GPT 的哪个档位？有没有发现某些任务用便宜的模型就完全够了？

📖 **相关阅读**：

- [3分钟搞懂大语言模型](../../01-basics/04-llm/README.md) - GPT 背后的基本原理
- [3分钟搞懂Transformer](../../01-basics/03-transformer/README.md) - GPT 名字里的 T 是什么
- [3分钟搞懂Token和上下文](../../01-basics/06-token-and-context/README.md) - API 按什么计费
- [3分钟搞懂Prompt工程](../../01-basics/07-prompt-engineering/README.md) - 怎么把需求说清楚
- [3分钟搞懂Claude](../02-claude/README.md) - GPT 的主要竞争对手
- [3分钟搞懂开源大模型](../14-open-source-llm/README.md) - 可以自己部署的模型

**资料来源**：

- OpenAI，API Pricing：https://developers.openai.com/api/docs/pricing
- OpenAI，Deprecations：https://developers.openai.com/api/docs/deprecations
- OpenAI，Introducing GPT-6.1 Terra（2026-10-26）：https://openai.com/index/introducing-gpt-6-1-terra/
- OpenAI，Introducing gpt-oss（2025-08-05）：https://openai.com/index/introducing-gpt-oss/
- OpenAI，Retiring GPT-4o and older models：https://openai.com/index/retiring-gpt-4o-and-older-models/
- OpenAI，ChatGPT is now a partner for your most ambitious work（ChatGPT Work）：https://openai.com/index/chatgpt-for-your-most-ambitious-work/
- TechCrunch，OpenAI launches GPT-6 Sol and Luna（2026-09-22）：https://techcrunch.com/2026/09/22/openai-launches-gpt-6-sol-and-luna/
- TechCrunch，OpenAI is finally merging ChatGPT's Chat and Work tabs（2026-11-02）：https://techcrunch.com/2026/11/02/openai-is-finally-merging-chatgpts-chat-and-work-tabs/
- 9to5Mac，OpenAI is retiring ChatGPT Classic app, will soon combine Chat and Work tabs in new app（2026-11-02）：https://9to5mac.com/2026/11/02/openai-is-retiring-chatgpt-classic-app-will-soon-combine-chat-and-work-tabs-in-new-app/
- OpenAI Help Center，Moving to the new ChatGPT desktop app：https://help.openai.com/en/articles/20001276-moving-to-the-new-chatgpt-desktop-app
- TechCrunch，ChatGPT rolls out ads（2026-02-09）：https://techcrunch.com/2026/02/09/chatgpt-rolls-out-ads/
- DataCamp，GPT-6 Astra: Features, Benchmarks, and Pricing：https://www.datacamp.com/blog/gpt-6-astra
- DataCamp，GPT-6.1 Terra: Benchmarks, Pricing and Access：https://www.datacamp.com/blog/gpt-6-1-terra
- ARC Prize，OpenAI's GPT-6 Astra on ARC-AGI-3（2026-09-03，文中排行榜图出处）：https://arcprize.org/blog/astra
- Wikipedia，GPT-5.4 词条：https://en.wikipedia.org/wiki/GPT-5.4

---

[📚 返回目录](../README.md) ｜ 下一篇：[3分钟搞懂Claude](../02-claude/README.md) ➡️
