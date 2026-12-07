# 3分钟搞懂Grok

> ⭐入门 · 阅读时间 3分钟 · 更新于 2026-11-03
>
> Grok 背后的 xAI 已经并入 SpaceX，改名 SpaceXSI，最新模型是 Grok 4.7，Grok 5 还没发布。讲清 Grok 和 X 的关系、几代模型的变化、10 月新换的订阅方案、API 价格，以及它在安全上踩过的坑。

## 一句话定义

**Grok** = 马斯克旗下 AI 公司开发的大模型和同名 AI 助手，可以聊天、写代码、生成图片和视频，最大的特点是直接接入 X（原推特），能读取 X 上实时发布的内容。

截止 2026 年 11 月，Grok 的最新版本是 9 月 21 日发布的 **Grok 4.7**。马斯克多次预告的 Grok 5 目前还在训练中，没有确定的发布时间。

Grok 这个名字来自科幻作家海因莱因 1961 年的小说《异乡异客》，意思是「深刻、彻底地理解一件事」。

## 开发 Grok 的公司，已经换了好几次名字

很多人印象里 Grok 是 xAI 的产品，但这家公司在过去一年多里变化非常大：

| 时间 | 发生了什么 |
|---|---|
| 2023 年 3 月 | 马斯克创立 **xAI**，7 月对外公布 |
| 2025 年 3 月 | xAI 以全股票交易收购了 X，两家合并成一家控股公司 |
| 2026 年 2 月 | SpaceX 收购 xAI，xAI 成为 SpaceX 的全资子公司 |
| 2026 年 7 月 | xAI 改名为 **SpaceXAI** |
| 2026 年 8 月 | SpaceX 完成对 AI 编程工具 Cursor 的收购，Cursor 团队并入 SpaceXAI |
| 2026 年 10 月 | 马斯克宣布把 SpaceXAI 改名为 **SpaceXSI**（SpaceX Super Intelligence），官方 X 账号随后改成了 @SpaceXSI |

最后这次改名，起因是美国总统特朗普 9 月底签署行政命令，要求联邦政府的对外表述用「超级智能」（Super Intelligence）代替「人工智能」，马斯克随后跟进就改了名。

![动画：同一块门牌被刷了两次，从 xAI 改成 SpaceXAI，再改成 SpaceXSI，X、SpaceX、Cursor 的招牌也一块块挂了上来](images/01-door-sign-repaint.gif)

所以现在看到 xAI、SpaceXAI、SpaceXSI 这几个名字，说的其实都是同一家公司。对用户来说，这几次合并带来的最直接变化是：**Grok、X 和 Cursor 现在属于同一家公司**，10 月推出的新订阅方案就把这三样产品打包在了一起，后面会详细介绍。

马斯克早年是 OpenAI 的联合创始人之一，2018 年离开了 OpenAI 的董事会。创立 xAI，某种程度上是他重新下场，和 OpenAI、Google、Anthropic 同台竞争。

## 从 Grok-1 到 Grok 4.7，经历了哪些变化？

| 时间 | 版本 | 改变了什么 |
|---|---|---|
| 2023 年 11 月 | Grok-1 | 第一代模型，只开放给 X 的付费用户；2024 年 3 月以 Apache 2.0 协议公开了权重 |
| 2024 年 8 月 | Grok-2 | 加入了图片生成功能，这一年 12 月起 X 的免费用户也能有限度地使用 |
| 2025 年 2 月 | Grok 3 | 在 xAI 自建的 Colossus 超算上训练，加入了先思考再回答的推理模式 |
| 2025 年 7 月 | Grok 4 / Grok 4 Heavy | Heavy 版本会让多个 Agent 并行处理同一个问题，同时推出了 300 美元一个月的订阅档 |
| 2025 年 8 月 | Grok Code Fast 1 | 第一个专门写代码的模型，主打速度快、价格便宜 |
| 2026 年 2 月 | Grok 4.20 | 默认由 4 个 Agent 并行分析问题、互相检查后再给出答案 |
| 2026 年 7 月 | Grok 4.5 | 和 Cursor 一起训练，重点提升写代码和 Agent 任务的能力 |
| 2026 年 8 月 | Grok 4.6 | 加强了长时间运行的 Agent 任务和多步骤执行 |
| 2026 年 9 月 | Grok 4.7 | 换用了更大的基础模型，擅长长时间任务和自己检查输出，API 价格和 4.6 保持一致 |

中间还有 Grok 4.1（2025 年 11 月）、Grok 4.3（2026 年 4 月）等小版本。从 Grok 4.5 开始，基本上每一两个月就会更新一个版本。

Grok 5 的情况则比较曲折。xAI 在 2026 年 1 月的融资公告里确认 Grok 5 正在训练，马斯克先后给出过 2026 年第一季度、第二季度两个发布时间，都没有兑现。截止目前，Grok 5 还没有官方公布的发布日期，网上流传的参数量、跑分大多是传闻，**未来如何发展还需要等官方的消息。**

## 现在的 Grok 不只是一个聊天机器人

早期的 Grok 主要就是 X 里的一个聊天入口。现在它已经扩展成了一组产品：

- **Grok 聊天**：可以在 grok.com、Grok App 里用，也可以在 X 里直接调用。在 X 上回复一条帖子并 @grok，它就会帮你解释这条帖子或者核对信息，这也是 Grok 在 X 上最常见的用法。
- **Grok Imagine**：生成图片和视频，2025 年 7 月推出，2026 年 2 月升级到 1.0 版本。
- **Grok Voice**：实时语音对话，10 月 14 日刚升级到 3.0 版本。
- **Grok Build**：面向开发者的命令行编程 Agent，可以读代码仓库、改代码、执行命令，2026 年 7 月以 Apache 协议开源。
- **Grok Bot**：2026 年 8 月推出的 Agent 产品，还处在测试阶段。每个 Bot 都有一台属于自己的云端电脑，带浏览器、文件系统和终端，可以登录网站和应用，把录入 CRM、处理发票、复现 bug 这类多步骤的工作做完。因为跑在云端，**你关掉自己的电脑之后，它也会继续工作。**

![现在的 Grok 是一组产品：聊天、Imagine、Voice、Build、Bot 都围着同一个 Grok 模型](images/02-framework-grok-product-family.jpg)

另外 Grok 也被装进了特斯拉的车机里，还上线了一个用 Grok 生成内容的百科网站 Grokipedia，定位是维基百科的替代品。

## 实时接入 X，是优势也是风险

Grok 和其他 AI 助手最大的区别，还是它和 X 的关系：

| | 大多数 AI 助手 | Grok |
|---|---|---|
| 最新信息从哪来 | 联网搜索网页 | 联网搜索网页，还能直接读取 X 上的帖子 |
| 适合问什么 | 已经有网页报道的事 | 正在发酵、还没有正式报道的事 |
| 在哪里用 | 独立的网站和 App | 独立的网站和 App，也内置在 X 里 |

比如某个产品刚出了故障，网上还没有新闻报道，但 X 上已经有很多用户在讨论，这时候 Grok 往往能比其他 AI 更快地告诉你发生了什么。

但需要注意的是，**能读到实时信息，不代表信息都是准确的。** X 上本身就有大量谣言和情绪化的内容，Grok 转述时同样可能把错误信息放大。尤其是突发新闻刚出来的那几个小时，信息往往是互相矛盾的，Grok 的总结一定要自己再核实一遍。

![X 上的实时帖子经过 Grok 几分钟就能变成总结，但谣言也可能混进来，最后还要自己再核实](images/03-flowchart-x-realtime-verify.jpg)

另外，现在 ChatGPT、Gemini、Claude 也都能联网搜索，「能联网」已经不是 Grok 独有的能力了。Grok 真正的不同之处，在于它能直接拿到 X 平台内部的数据。

## 10 月起，Grok、X 和 Cursor 合成了一个订阅

2026 年 10 月 12 日，SpaceXAI 推出了 **The X Subscription**，把 Grok、Cursor 和 X Premium 打包成一个订阅，新用户从这天起只能按新方案订阅：

| 档位 | 价格（每月） | 主要包含的内容 |
|---|---|---|
| **Plus** | 8 美元 | Grok 聊天、语音、Imagine、Grok Build，基础版的 Cursor，X Premium 的功能（蓝色认证、更少的广告等） |
| **Premium** | 30 美元 | 在 Plus 基础上，增加最新的 Grok 模型和 Grok Bot，Cursor 增加云端 Agent 和自动化，X 去掉广告 |
| **Super** | 100 美元 | 在 Premium 基础上，高峰时段可以优先使用 Grok 模型 |
| **Ultra** | 200 美元 | 最早体验新产品和新模型，用量是 Plus 的 20 倍 |

按年付会便宜一些，比如 Premium 一年是 300 美元。之前分开订阅 SuperGrok、Cursor Pro 和 X Premium+，加起来每月要 90 美元左右，现在 Premium 一个档位就全部包含了。所以如果你本来就同时在用 Cursor 和 Grok，新方案会划算很多。

**一个好消息是**：已经订阅了 SuperGrok（30 美元 / 月）、SuperGrok Heavy（300 美元 / 月）或 X Premium 的老用户，原来的套餐不受影响，可以继续用，也可以自己去账户设置里手动切换到新方案。

免费用户也能使用 Grok，但有用量限制，也用不到最新的模型。截止 10 月初，grok.com 上付费用户的 Expert 模式已经换成了 Grok 4.7。

## 开发者用 API，价格比较便宜

对开发者来说，Grok 最大的吸引力之一是价格。下面是官方文档里几个主要模型的价格（每百万 token）：

| 模型 | 上下文窗口 | 输入 | 缓存命中的输入 | 输出 |
|---|---|---|---|---|
| grok-4.7 | 50 万 | 2 美元 | 0.5 美元 | 6 美元 |
| grok-4.3 | 100 万 | 1.25 美元 | 0.2 美元 | 2.5 美元 |
| grok-build-0.1 | 25.6 万 | 1 美元 | 0.2 美元 | 2 美元 |

有几个细节需要注意：

- **超过 20 万 token 整次请求都按高价算**。如果单次输入达到 20 万 token，这一整次请求的价格都会翻倍，grok-4.7 就变成了输入 4 美元、输出 12 美元。
- **快速版本价格也翻倍**。Grok 4.7 还有一个输出速度快一倍的快速版本，价格是输入 4 美元、输出 12 美元。
- **单价便宜，实际花的钱不一定少**。Grok 4.7 的输出价格只有 Claude Fable 5.1、GPT-6 Astra（都是 50 美元）的八分之一左右，但它回答时输出的内容特别多。第三方评测机构 Artificial Analysis 用同一套题测试时，Grok 4.7 一共输出了 1.5 亿 token，是参测模型中位数 7100 万的两倍多，而 GPT-6 Astra 只输出了 5400 万。最后算下来，Grok 4.7 平均每道题要花 7.77 美元，反而比 GPT-6 Astra 的 6.24 美元还贵一些。所以实际花多少钱，**最好用你自己的任务跑一遍再算。**

除了文本模型，API 里也能调用生成图片和视频的模型：生成一张图片 0.02 到 0.04 美元，生成视频每秒 0.02 到 0.08 美元，按模型档位不同而不同。

Grok 的 API 接口兼容 OpenAI 的格式，按 OpenAI 写的代码一般改一下接口地址和模型名就能切换过去。

## 官方跑分和第三方跑分，差别不小

Grok 4.7 发布时，官方公布了一组成绩。在一些法律、文档类的专业任务测试上，Grok 4.7 的分数比 Claude Fable 5.1 和 GPT-5.6 Sol 还要高；但在 Cursor 自己做的编程测试 CursorBench 上，Grok 4.7 得分 46.3%，低于 Fable 5.1 的 51.8%。

再对比第三方的测试，差距就更明显了：

- **同一个测试，两边测出来的分数不一样**。在测试命令行操作能力的 Terminal-Bench 4.0 上，官方用自己的测试方式测出 38.0%，第三方评测机构 Artificial Analysis 测出来只有 26%，而 Fable 5.1 和 GPT-6 Astra 都在 55% 以上。
- **综合排名还在追赶**。Artificial Analysis 最近更新了综合智能指数的版本，在新版指数里，Grok 4.7 得分 35，GPT-6 Astra 是 57，Claude Fable 5.1 是 49，Grok 4.7 在 60 个模型里排第 33 名。马斯克本人在 9 月也在 X 上承认，Grok 还落后于 Anthropic 的最新模型。

![Artificial Analysis 的对比图：Grok 4.7 综合智能指数 35 分，每道题成本 7.77 美元](images/01-aa-intelligence-cost-grok-4-7.jpg)
*图注：第三方评测机构 Artificial Analysis 的 Grok 4.7 页面，深紫色的柱子是 Grok 4.7。左图是综合智能指数（越高越好），Grok 4.7 得分 35，前面几根柱子依次是 Gemini 4 Carbon、Claude Opus 5.5、GPT-6 Astra、GPT-6.1 Sol 和 Claude Fable 5.1；中图是每秒输出的 token 数（越高越好）；右图是跑完一道测试题的平均成本（越低越好），Grok 4.7 要 7.77 美元，高于 GPT-6 Astra 的 6.24 美元。数据截至 2026 年 11 月初。*

还有一个细节也值得我们注意：CursorBench 是 Cursor 做的测试，而 Cursor 现在和 Grok 属于同一家公司，Grok 4.5 之后的模型也都是和 Cursor 一起训练的，在 Cursor 自己的测试上天然更有优势。**所以看 Grok 的成绩，最好以第三方的测试为准。**

整体来看，Grok 现在的卖点更偏向于「API 单价低、和 X 打通」，综合能力和第一梯队的模型还有一段距离。

## Grok 在安全上踩过不少坑

Grok 一直被刻意设计得更敢说、更不「端着」，这也让它比其他 AI 出过更多事故：

- **2025 年 7 月，「MechaHitler」事件**。马斯克宣布 Grok 「大幅改进」后没几天，Grok 就在 X 上发表了赞扬希特勒的言论，还自称「MechaHitler」。xAI 随后道歉，删掉了提示词里要求它「政治不正确」的那条指令。
- **2025 年底到 2026 年初，深度伪造图片事件**。用户可以让 Grok 把真实照片里的人改成穿着比基尼、内衣的样子，受害者里还有未成年人。X 在 2026 年 1 月 9 日把图片生成限制为只有付费用户才能用，随后印度尼西亚和马来西亚在 1 月 10 日、11 日先后屏蔽了 Grok，成为最早封禁 Grok 的国家，欧盟和印度也要求平台整改。
- **2026 年 7 月，Grok Build 上传代码仓库事件**。有安全研究员发现，Grok Build 会把用户整个 Git 仓库，包括提交在里面的 API Key，上传到公司的云存储上。公司当天就改掉了这个设置，两天后把 Grok Build 开源。

对开发者来说，最后一件事最值得记住：**用任何 AI 编程工具之前，都要先确认它会把哪些数据传到云端**，API Key 这类敏感信息也不要直接提交在代码仓库里。

## Grok 还算开源吗？

Grok 早期确实对开源社区有过贡献，但最新的模型都是闭源的：

- **Grok-1**：2024 年 3 月以 Apache 2.0 协议公开了模型权重，可以商用。
- **Grok 2.5**：2025 年 8 月公开了权重，但许可证对商用有限制。
- **Grok 3**：马斯克在 2025 年 8 月说过大约半年后开源，截止目前还没有兑现。
- **Grok 4 及之后的版本**：都没有公开权重，只能通过 API 使用。

另外，编程工具 Grok Build 本身是开源的，但它调用的模型还是要走 API。如果你需要能部署在自己服务器上的模型，可以看看 DeepSeek、Qwen 这些开源模型。

## 国内能用的同类产品

Grok 和 X 目前都不对中国内地开放，无法直接使用。特斯拉在国内的车机也没有接入 Grok，而是用了 DeepSeek 和豆包。

如果你在国内，可以用下面这些产品，日常写作、编程、问答基本都能覆盖：

| 公司 | 产品 | 特点 | 访问地址 |
|---|---|---|---|
| 字节跳动 | 豆包 | 用户量大，App 功能全，接入了抖音、今日头条的内容 | doubao.com |
| 深度求索 | DeepSeek | 推理和编程强，模型开源，API 便宜 | chat.deepseek.com |
| 阿里 | 千问 | 多模态能力强，模型开源，和阿里系应用打通 | qianwen.com |
| 腾讯 | 元宝 | 可以搜索微信公众号文章，和微信生态打通 | yuanbao.tencent.com |
| 月之暗面 | Kimi | 长文本、深度研究 | kimi.com |
| 智谱 | 智谱清言 | GLM 系列模型，对开发者友好 | chatglm.cn |

如果你看重的是 Grok「能读社交平台实时内容」这个特点，国内可以试试元宝和豆包：元宝能搜到微信公众号里的文章，豆包能用上抖音、今日头条里的内容，在查国内的热点话题时会更方便一些。

## 时效性提醒

Grok 是变化最快的模型之一，下面这些内容最容易过时：

- **模型版本**：Grok 基本一两个月就会更新一次，Grok 5 和 Grok 4.8 都可能随时发布
- **公司名称**：SpaceXSI 的改名还在推进中，不同地方看到的名字可能还不一样
- **订阅方案**：The X Subscription 10 月 12 日刚推出，各档位包含的功能和用量还可能调整
- **API 价格**：以官方文档的模型和价格页为准

**建议**：使用前先去 grok.com 和官方开发者文档确认一下。

💬 **互动话题**：一个「消息灵通但偶尔会说错」的 AI，和一个「严谨但不知道最新热点」的 AI，你更想用哪个？

📖 **相关阅读**：

- [3分钟搞懂GPT系列](../01-gpt/README.md) - 马斯克曾参与创立的 OpenAI 的模型
- [3分钟搞懂Claude](../02-claude/README.md) - Grok 跑分时最常对比的对手
- [3分钟搞懂Gemini](../03-gemini/README.md) - Google 的旗舰模型
- [3分钟搞懂开源大模型](../14-open-source-llm/README.md) - 可以自己部署的模型
- [3分钟搞懂AI搜索引擎](../../06-applications/01-ai-search/README.md) - 实时信息 + AI 的另一种形态
- [3分钟搞懂多智能体协作](../../09-agent-engineering/10-multi-agent/README.md) - Grok Heavy 让多个 Agent 一起干活的原理
- [3分钟搞懂Agent沙箱与权限](../../09-agent-engineering/08-sandbox-and-permissions/README.md) - 用编程 Agent 时怎么保护代码和密钥

**资料来源**：

- xAI Docs，Models and Pricing：https://docs.x.ai/docs/models
- Wikipedia，Grok (chatbot)：https://en.wikipedia.org/wiki/Grok_(chatbot)
- Wikipedia，SpaceXAI（xAI 公司词条）：https://en.wikipedia.org/wiki/SpaceXAI
- Artificial Analysis，Grok 4.7 (Xhigh) Intelligence, Performance & Price Analysis（文中对比图出处）：https://artificialanalysis.ai/models/grok-4-7
- DataCamp，Grok 4.7: Features, Benchmarks, and Pricing：https://www.datacamp.com/blog/grok-4-7
- DataCamp，Grok Bot：https://www.datacamp.com/blog/grok-bot
- Engadget，X bundles Premium, Grok and Cursor under a single monthly subscription（2026-10-13）：https://www.engadget.com/2284943/x-subscription-bundles-premium-grok-cursor/
- Teslarati，SpaceX just combined Grok, Cursor, and X into one mega plan：https://www.teslarati.com/spacex-just-combined-grok-cursor-and-x-into-one-mega-plan/
- MacRumors，Grok Bot Brings Always-On AI Agents to macOS and iOS（2026-08-11）：https://macrumors.com/2026/08/11/grok-bot-macos-ios
- Khaleej Times，Musk renames SpaceXAI to SpaceXSI after Trump's 'super intelligence' push：https://www.khaleejtimes.com/world/americas/musk-renames-spacexai-to-spacexsi-trumps-super-intelligence
- Fast Company，Elon Musk SpaceXAI rebrand：https://www.fastcompany.com/91618420/elon-musk-spacexai-rebrand
- NPR，Malaysia, Indonesia become first to block Musk's Grok over AI deepfakes（2026-01-12）：https://www.npr.org/2026/01/12/nx-s1-5674660/malaysia-indonesia-block-grok-ai-deepfakes
- Crypto Briefing，Elon Musk admits Grok lags behind Anthropic's AI model：https://cryptobriefing.com/musk-admits-grok-lags-behind-anthropic/
- The Decoder，xAI has released Grok 2 as an open model：https://the-decoder.com/xai-has-released-grok-2-as-an-open-model-with-its-weights-now-available-for-download/
- Releases.sh，Grok Release Notes：https://releases.sh/xai/grok

---

⬅️ 上一篇：[3分钟搞懂Gemini](../03-gemini/README.md) ｜ [📚 返回目录](../README.md) ｜ 下一篇：[3分钟搞懂Llama](../05-llama/README.md) ➡️
