# 3分钟搞懂Claude

> ⭐入门 · 更新于 2026-12-28
>
> Claude 现在分成 Fable、Opus、Sonnet、Haiku 四档，最贵和最便宜的单价差了 80 倍。本文讲清四个档位怎么选、Fable 和 Mythos 的区别、订阅套餐和 API 的真实价格，以及国内用户要注意的限制。

## 一句话定义

**Claude** = 美国 AI 公司 Anthropic 开发的一系列大语言模型，也是这家公司做的 AI 助手产品的名字。它能读懂文字、图片和文档，帮你写作、分析资料、写代码，还能作为 Agent 连续几个小时操作电脑、处理任务。

截止 2026 年 12 月，Claude 已经发展到第五代，并且按能力和价格分成了四个档位：定位最高、价格最贵的 **Fable**，以及旗舰的 **Opus**、主力的 **Sonnet**、便宜快速的 **Haiku**。所以现在问「我该用哪个 Claude」，先要看的是档位，再看版本号。

如果你只记得 Claude 是「GPT 的竞争对手、比较谨慎、上下文长」，那这些印象已经有点过时了：现在几家头部模型的上下文基本都到了 100 万 token，而 Claude 这两年真正拉开差距的地方，是写代码和 Agent 类任务。

## Claude 和 Anthropic 是什么关系

Claude 背后的公司叫 **Anthropic**，2021 年由 Dario Amodei、Daniela Amodei 兄妹和几位 OpenAI 前员工一起创立。Dario 离开 OpenAI 之前是那边的研究副总裁，参与过 GPT-2、GPT-3 的研发。

他们出来创业的主要原因，是觉得 AI 能力越强，安全问题就越要放在前面考虑。所以 Anthropic 从一开始就把「安全」当成公司的核心定位，这也影响了 Claude 的很多设计：

- **Constitutional AI（宪法式 AI）**：Anthropic 给 Claude 写了一份「宪法」，列出它应该遵守的原则，训练时让模型按这些原则检查和修正自己的回答，而不是完全靠人工一条条标注。2026 年 1 月，Anthropic 公开了重写后的新版宪法，不只列出原则，还解释了每条原则背后的原因，目的是让模型遇到没见过的情况时也能做出合理判断。2026 年 12 月，这份宪法又更新了一版：篇幅缩短了很多，不再把「安全、道德、遵守 Anthropic 的规则、帮上忙」排成固定的四级顺序，但安全仍然是最高优先级，另外还新增了 Claude 和多个 AI Agent 一起自主工作时该怎么做的内容。
- **按风险分级部署**：能力越强的模型，配套的安全限制也越多。后面会讲到的 Mythos 和 Fable，就是同一个模型在不同安全限制下的两个版本。

Anthropic 现在也是全球估值最高的 AI 公司之一。它的主要投资方包括亚马逊和谷歌，2026 年 2 月完成了 300 亿美元的 G 轮融资，投后估值 3800 亿美元；5 月又完成 650 亿美元的 H 轮融资，投后估值达到 9650 亿美元，超过了 OpenAI 当时的估值。2026 年 11 月 19 日，Anthropic 在纳斯达克上市，股票代码是 ANT，发行价为每股 83 美元，发行总规模约 935 亿美元。

需要注意的是，Claude 订阅和 API 是两套东西：**claude.ai** 是 Anthropic 自己做的应用，按月订阅；**Claude API** 是开放给开发者调用模型的接口，按 token 用量付费。另外，Claude 模型也可以通过亚马逊 AWS、谷歌云和微软 Azure 调用，很多企业其实是通过这些云平台在用 Claude。

## 从 Claude 1 到 Claude 5，真正实质性改变的几次升级

Claude 的版本号比较多，下面只列出真正改变了什么的几次：

| 时间 | 版本 / 事件 | 改变了什么 |
|---|---|---|
| 2023 年 3 月 | Claude 1 | Anthropic 第一个公开的模型 |
| 2023 年 7 月 | Claude 2 | 上下文扩展到 10 万 token，当时一次能读完一本书的模型很少 |
| 2024 年 3 月 | Claude 3 系列 | 第一次分成 Haiku、Sonnet、Opus 三个档位，开始能看懂图片 |
| 2024 年 6 月 | Claude 3.5 Sonnet | 中档模型的能力超过了上一代旗舰 Opus，同时推出 Artifacts 功能 |
| 2024 年 10 月 | Computer Use | Claude 第一次能看屏幕、移动鼠标、敲键盘，直接操作电脑 |
| 2024 年 11 月 | MCP 协议 | 开源了连接 AI 和外部工具的标准协议，后来被 OpenAI、谷歌等公司跟进支持 |
| 2025 年 2 月 | Claude 3.7 Sonnet、Claude Code | 第一个能自己决定要不要深度思考的混合推理模型；同时推出命令行编程工具 Claude Code |
| 2025 年 5 月 | Claude 4 系列 | 编程和长时间 Agent 任务明显增强，Claude Code 正式开放 |
| 2025 年 11 月 | Claude Opus 4.5 | 旗舰 Opus 的 API 价格从每百万 token 15 / 75 美元降到 5 / 25 美元 |
| 2026 年 2 月 | Claude Opus 4.6、Sonnet 4.6 | 旗舰 Opus 第一次支持 100 万 token 上下文，模型可以按任务难度自动决定思考多久 |
| 2026 年 4 月 | Claude Mythos Preview | 能力明显超过 Opus 的新档位，但因为网络安全能力太强，只开放给少数做安全防御的机构 |
| 2026 年 6 月 | Claude Fable 5、Mythos 5 | Mythos 级别的模型第一次面向所有人开放，对外的版本叫 Fable |
| 2026 年 9 月 | Claude Fable 5.1、Opus 5.5、Sonnet 5.5 | Fable 5.1 在 9 月 1 日发布；Opus 5.5 在 9 月 22 日发布，开启了 5.5 这一代；Sonnet 5.5 在 9 月 28 日跟进 |
| 2026 年 10 月 | Claude Haiku 5.5 | 10 月 7 日发布，输入价格是 Haiku 4.5 的十分之一 |
| 2026 年 11 月 | Claude Fable 5.2、Mythos 5.2 | 11 月 9 日发布，能力提升的同时，API 价格比 5.1 降了 20% |
| 2026 年 12 月 | Claude Opus 5.6、Sonnet 5.6 | 12 月 21 日发布，价格和 5.5 一样；Sonnet 5.6 成了免费版的默认模型 |

中间还有不少小版本，比如 2025 年的 Opus 4.1、Sonnet 4.5、Haiku 4.5，以及 2026 年的 Opus 4.7、Opus 4.8、Sonnet 5、Opus 5。光 2026 年这一年，Anthropic 就发布了将近 20 个模型，**所以如果你看到一篇半年前的 Claude 教程，里面推荐的模型很可能已经不是最新的了。**

## 现在的四个档位怎么选

截止 2026 年 12 月，Claude 每个档位的最新模型是这样的：

| 档位 | 当前最新版本 | 定位 | 上下文 | API 价格（每百万 token，输入 / 输出） |
|---|---|---|---|---|
| **Fable** | Claude Fable 5.2 | 定位最高，处理最难、最长的任务 | 100 万 | 8 美元 / 40 美元 |
| **Opus** | Claude Opus 5.6 | 旗舰档，长时间的编程和 Agent 任务 | 100 万 | 4 美元 / 20 美元 |
| **Sonnet** | Claude Sonnet 5.6 | 主力档，日常编程、写作、企业应用 | 100 万 | 2 美元 / 10 美元 |
| **Haiku** | Claude Haiku 5.5 | 便宜快速，适合分类、信息提取、批量处理 | 100 万 | 0.1 美元 / 0.5 美元（单次输入不超过 10 万 token 时） |

有几个细节值得注意：

- **不同档位的版本号不一定同步**。Opus 和 Sonnet 已经更新到 5.6，Fable 现在是 5.2，Haiku 还是 5.5。比较两个模型时，档位和版本号都要看，不能只看其中一个。
- **最贵和最便宜的单价差了 80 倍**。同样处理一百万 token 的输入，Fable 5.2 要 8 美元，Haiku 5.5 只要 0.1 美元。
- **档位高不代表每项都更强**。按档位来说，Fable 比 Opus 高一档，但 Opus 5.6 比 Fable 5.2 晚发布了六周，在 Anthropic 公布的对比表里，Opus 5.6 的分数全部高于 Fable 5.2，而单价只有 Fable 的一半。Anthropic 官方文档的建议也是先从 Opus 5.6 开始用，如果把思考力度调高之后效果还是不够，再换成 Fable 5.2，**所以现在大部分任务其实用不到 Fable**。日常写代码，Sonnet 5.6 一般就够用了。

### Fable 和 Mythos 是什么关系？

这两个名字经常让人搞混。简单说，**Fable 和 Mythos 是同一个模型，区别在于安全限制不一样**：

- **Fable**：面向所有人开放的版本。它带有专门的安全分类器，遇到网络攻击、生物化学这类高风险请求，以及疑似想「蒸馏」模型能力的请求，会拒绝回答，或者把请求转交给更早的 Opus 模型来处理。因为正常请求也可能被误拦，Anthropic 一直在调整这套分类器，按它的说法，Fable 5.2 的拦截次数比 5.1 减少了大约 55%。
- **Mythos**：放宽了部分网络安全和生物领域限制的版本，需要通过审核才能使用。最早只有 Project Glasswing 计划里的少数机构能用，目的是让防御方先用能力最强的模型去找漏洞、修漏洞。现在改成了按验证计划申请：做网络安全的走 Cyber Verification Program，其中做防御工作的 Defense 级别个人也可以申请；做生命科学研究的机构走 Life Sciences Verification Program。

对普通用户和大部分开发者来说，能用到的就是 Fable。

![Fable 和 Mythos 是同一个模型：Fable 带安全分类器、所有人可用，Mythos 要审核后才能用，面向安全防御和生命科学](images/03-comparison-fable-vs-mythos-v2.jpg)

## claude.ai 里能用到哪个模型？

如果你是通过 claude.ai 网页、桌面端或手机 App 使用 Claude，能用哪些档位取决于你开的套餐（以下是美国定价）：

| 套餐 | 价格 | 能用的模型 | 说明 |
|---|---|---|---|
| **Free** | 0 美元 | Sonnet（默认 Sonnet 5.6）、Haiku | 每 5 小时和每周都有用量上限，不包含 Claude Code |
| **Pro** | 20 美元 / 月（按年付每月 17 美元） | Opus、Sonnet、Haiku；Fable 要额外用积分 | 包含 Claude Code、Claude in Chrome、Claude Duet 等功能 |
| **Max** | 100 美元 / 月 | 四个档位都能用 | 每 5 小时和每周的用量都是 Pro 的 5 倍；Fable 最多占每周用量的一半；每月附送 100 美元 API 积分，高峰期优先 |
| **Ultra** | 200 美元 / 月 | 四个档位都能用 | 包含 Max 的全部权益；通过验证的账号没有 5 小时用量上限，每周用量是 Pro 的 10 倍；每月附送 200 美元 API 积分 |
| **Team** | 标准席位每人 25 美元 / 月（按年付 20 美元），高级席位每人 125 美元 / 月（按年付 100 美元） | Opus、Sonnet、Haiku；高级席位可用 Fable，标准席位用 Fable 要额外用积分 | 2 到 150 人的团队，默认不用你的数据训练模型；每月附送 API 积分，整个团队最多 500 美元 |
| **Enterprise** | 每人 20 美元 / 月起（至少 20 个席位），用量按 API 价格另算 | 四个档位都能用 | 支持单点登录、审计日志、自定义数据保留期限等管理功能 |

![Claude 官网价格页的四档个人套餐：Free、Pro、Max、Ultra](images/01-claude-pricing-2026-12.jpg)
*图注：Claude 官网价格页（claude.com/pricing）上的个人套餐，截图时间为 2026 年 12 月 28 日。从左到右依次是 Free（免费）、Pro（按年付每月 17 美元，按月付 20 美元）、Max（每月 100 美元）、Ultra（每月 200 美元）。Max 一栏写着用量是 Pro 的 5 倍，Fable 最多占每周用量的一半，每月送 100 美元 API 积分；Ultra 一栏写着通过验证的账号没有 5 小时上限，每周用量是 Pro 的 10 倍，每月送 200 美元 API 积分。团队版和企业版在同一页的「Team & Enterprise」标签下。*

Max 和 Ultra 这两档是 2026 年 10 月底改的名字：原来 100 美元的 Max 5x 现在叫 **Max**，原来 200 美元的 Max 20x 改名为 **Ultra**，价格都没有变，老用户会被自动转过去。Ultra 最大的变化是取消了 5 小时的用量上限，只保留每周的上限，这样连续跑几个小时的 Claude Code 任务就不会在中途被卡住。Anthropic 会根据账号和付款记录自动验证 Ultra 账号，验证完成之前仍然有临时的用量限制。**所以如果你在网上看到「Max 5x」「Max 20x」的说法，说的其实就是现在的 Max 和 Ultra。**

如何选 Claude 套餐：偶尔用用，免费版就够了；每天都用、想用 Opus 或者 Claude Code，可以开 Pro；如果你重度使用 Claude Code、经常碰到用量上限，或者需要用 Fable 处理复杂任务，再考虑 Max；如果你经常让 Claude Code 连续工作好几个小时，被 5 小时上限打断，再考虑 Ultra。

## Claude 不只是一个聊天工具

很多人对 Claude 的印象还停留在「一个聊天网页」，其实 Anthropic 这两年推出了好几个产品，覆盖的场景已经很广：

- **Claude 聊天**：日常问答、写作、分析文档。支持 Projects（把相关资料和对话放在一个项目里）、Artifacts（直接生成可以运行的网页、图表和文档）、记忆功能和联网搜索。
- **Claude Code**：面向开发者的编程 Agent，可以在终端、IDE 或网页里读你的代码仓库、改代码、跑测试、提交代码。它也是目前最主流的 AI 编程工具之一，很多开发者开 Claude 会员主要就是为了用它。
- **Claude Cowork**：面向非开发者的桌面端 Agent，用的是和 Claude Code 一样的底层能力，但不需要写代码。你可以让它整理本地文件、做表格和 PPT、处理一连串的办公任务。2026 年 1 月开始测试，4 月正式开放给所有付费用户。
- **Claude in Chrome**：浏览器插件，让 Claude 直接在网页上帮你点击、填表、整理信息，2026 年 8 月正式开放。
- **Claude Design**：2026 年 4 月推出的设计工具，可以用对话的方式做出网页原型、幻灯片等设计稿。12 月它已经并入 Claude 主界面，所有套餐都能用，原来的独立网站在 12 月 14 日关闭了。
- **Claude Duet**：会主动干活的 Agent，它会查看你连接的邮箱、日历等工具，不用等你开口就能把任务接过去做。2026 年 12 月 10 日结束预览，Pro、Max、Ultra 和 Team 套餐可以用，不过能不能用还要看你所在的国家和地区。

![Claude 的六个主要产品：聊天、Claude Code、Cowork、Claude in Chrome、Claude Design 和 Claude Duet](images/04-framework-claude-product-family-v2.jpg)

另外，Anthropic 提出的 **MCP**（连接外部工具的协议）和 **Skills**（把做事方法打包给 AI 用的技能包）都已经成了行业里通用的做法，也都捐给了 Linux 基金会旗下的 Agentic AI Foundation 来维护，不只是 Claude 在用。

## 开发者用 API，先算清楚账

对开发者来说，选模型其实就是在效果和成本之间做取舍。下面是 Claude 官方文档里几个最新模型的标准价格（每百万 token）：

| 模型 | 输入 | 缓存命中的输入 | 输出 |
|---|---|---|---|
| claude-fable-5-2 | 8 美元 | 0.2 美元 | 40 美元 |
| claude-opus-5-6 | 4 美元 | 0.2 美元 | 20 美元 |
| claude-sonnet-5-6 | 2 美元 | 0.1 美元 | 10 美元 |
| claude-haiku-5-5 | 0.1 美元 | 0.01 美元 | 0.5 美元 |

我们拿一个实际场景来算一笔账：假设要给 1 万篇文档写摘要，每篇输入 2000 token、输出 500 token，总共是 2000 万 token 的输入和 500 万 token 的输出。

- 用 **Haiku 5.5**：输入 2 美元 + 输出 2.5 美元 = 4.5 美元
- 用 **Sonnet 5.6**：输入 40 美元 + 输出 50 美元 = 90 美元
- 用 **Opus 5.6**：输入 80 美元 + 输出 100 美元 = 180 美元
- 用 **Fable 5.2**：输入 160 美元 + 输出 200 美元 = 360 美元

同一件事，成本从三十多元人民币到两千多元人民币不等。摘要这种目标明确的任务，Haiku 一般就能胜任，没有必要用 Fable。

算账时还有两个容易忽略的地方：

- **Haiku 5.5 有长输入加价**。单次输入不超过 10 万 token 时是上面的价格；超过 10 万 token，整个请求都按 0.5 / 2.5 美元计算，价格变成原来的 5 倍。

![动画：文档一页页倒进量杯，水位越过 10 万的红线后，价签从 0.1 美元翻成 0.5 美元，整个请求都变贵；拿走一页，又退回原价](images/01-jug-overflow.gif)

- **新模型的 token 数会变多**。从 Opus 4.7 开始，Claude 陆续换成了新的分词方式，同样一段文字，在 Sonnet 5.6、Haiku 5.5 上算出来的 token 数大约比 Sonnet 4.6、Haiku 4.5 多 30%。所以从老模型迁移过来时，**不能只看单价，要用自己的真实数据重新测一下实际花费**。

另外还有几个省钱的办法：

- **用 Batch 接口**：不着急要结果的任务，提交到批量接口，价格直接打五折，一般在 24 小时内返回。
- **用好提示词缓存**：每次请求开头相同的部分（比如系统提示词、工具说明）如果命中缓存，输入价格只有原价的一成甚至更低，Opus 5.6 和 Sonnet 5.6 是原价的 5%，Fable 5.2 只有 2.5%。
- **调低思考力度**：新模型都支持 effort 参数，可以在 low 到 max 之间调整思考的深度。简单任务调低一档，就能明显减少输出的 token 数。

反过来，如果你需要更快的速度，Fable 5.2 和 Opus 5.5 还提供快速模式，输出速度最高能提升到 2.5 倍左右，价格是标准价的两倍。Opus 5.6 的快速模式目前只能在谷歌云上用，Anthropic 自己的 API 还要再等一等。

如果你的项目里还在用老模型，也要注意下线时间：Claude Opus 4 和 Sonnet 4 已经在 2026 年 6 月 15 日下线，Opus 4.1 在 8 月 5 日下线，Sonnet 4.5 在 11 月 30 日下线，下一个是 Opus 4.5，会在 2027 年 1 月 22 日下线。**建议提前迁移并重新测试一遍效果**，不要等到接口报错了才发现。

## Claude 很强，也不是每项都是第一

Opus 5.6 发布时，Anthropic 公布了一张对比表，把它和自家的 Opus 5.5、Fable 5.2，以及 OpenAI 的 GPT-6.3 Astra、谷歌的 Gemini 4 Neon 放在一起比：

![Anthropic 发布的 Opus 5.6 跑分对比表，和 Opus 5.5、Fable 5.2、GPT-6.3 Astra、Gemini 4 Neon 比较 11 项测试](images/02-opus-5-6-benchmark-table.jpg)
*图注：Anthropic 在 Claude Opus 5.6 发布页公布的对比表（2026 年 12 月 21 日）。每一行是一项测试，从上到下依次是：两项 Agent 编程测试（FrontierCode 2.0、Terminal-Bench 4.1）、Agent 科研任务（Terminal-Bench-Science）、法律工作（Harvey LAB 2.0，单位是 Elo 分）、综合智能（AA Intelligence Index）、业务流程自动化（AutomationBench 1.5）、医疗健康（HealthBench Professional）、视觉推理（BenchCAD 2.1，允许用工具）、机器人（RoboDojo Sim）、网络安全（CVE Rediscovery）、计算材料科学（Anthropic 内部测试）。每一行分数最高的格子会被标上颜色，绿色是 Opus 5.6，灰色是 Gemini 4 Neon；「–」表示没有这项成绩。*

这张表能看出三件事：

- **Opus 5.6 在大部分测试里排第一**，11 项里有 10 项最高。和上一代 Opus 5.5 比，Agent 编程的 FrontierCode 2.0 从 47.3% 提到了 57.6%，Agent 科研任务从 58.7% 提到了 79.3%。
- **新的 Opus 已经超过了 Fable**。表里每一项 Opus 5.6 的分数都高于 Fable 这一列，其中网络安全那一项用的是 Mythos 5.2 的成绩。这也是前面说「大部分任务用不到 Fable」的依据。
- **其他家的模型也有领先或接近的项目**。业务流程自动化的第一名是 Gemini 4 Neon（71.0% 对 63.0%）；Agent 科研任务上，GPT-6.3 Astra 和 Opus 5.6 只差 0.4 个百分点（78.9% 对 79.3%）。

另外要注意，这张表是 Anthropic 自己测、自己公布的，看分数的同时有两点要注意：

- **测试方式会影响分数**。同一个测试，用不同的工具、不同的思考力度去跑，分数可能差很多，各家公布的通常是对自己最有利的配置。表里有些格子标着「Xhigh effort」「High effort」（用的思考力度），网络安全那一项还是在关掉安全限制的情况下测的，说明测试条件也不完全一样。
- **不同测试的排名不一样**。Claude 在编程、Agent、长时间任务上一直比较强，但在一些推理和多模态测试上，GPT 和 Gemini 也各有领先的项目。Anthropic 在发布 Opus 5.5 时自己也提到，到了现在这个能力水平，跑分上的差距已经不能可靠地反映实际使用中的差距。**最好的办法是拿你自己的真实任务去试一下。**

## 关于 Claude 的几个常见误解

**误解 1：Claude 比较「笨」，因为它老是拒绝**

早期的 Claude 确实比较容易拒绝回答，但现在的拦截主要集中在网络攻击、生物化学这类高风险领域，Opus 5.6 又新增了密码学研究和大模型预训练研究，而且多数情况下是转给更早的模型来回答，并不是直接拒绝。正常的写作、编程和分析任务，基本不会碰到。如果你做的是正当的安全工作，比如代码安全审查，偶尔被误拦也是有可能的，可以换个更具体的说法说明用途，经常被拦的话可以申请前面说的 Cyber Verification Program。

**误解 2：最贵的模型效果一定最好**

Fable 是定位最高、价格最贵的一档，但它思考时间更长、花钱更多，而且现在 Opus 5.6 在官方对比表里的分数已经超过了它。对于目标明确的任务，Sonnet 甚至 Haiku 的效果和 Fable 差不多，速度却快得多。**按任务难度选档位，比一律用最贵的更划算。**

**误解 3：订阅了 Claude 会员，就能直接调用 API**

claude.ai 的订阅和 API 是分开计费的。Pro 会员不能拿来调用 API，API 充的钱也不能抵扣会员费。唯一的例外是 Max、Ultra 和 Team 套餐每月会附送一部分 API 积分（Max 是 100 美元，Ultra 是 200 美元，Team 标准席位每人 20 美元、高级席位每人 100 美元，整个团队最多 500 美元），这些积分只能用在 API 调用上，不能用来抵扣 Claude Code 和聊天里超出的用量，当月没用完也不会累积到下个月，超出积分的部分也还是要另外付费。

## 用 Claude 时要注意什么？

- **它还是会出错**。模型能力再强，也会编造不存在的事实、引用和数据。涉及数字、法律、医疗这类问题时，一定要自己再核对一遍。
- **模型知识有截止时间**。模型本身只知道训练数据里的内容，Opus 5.6 和 Sonnet 5.6 的知识截止到 2026 年 10 月，Fable 5.2 和 Haiku 5.5 截止到 2026 年 6 月，想知道最近发生的事，需要开启联网搜索。
- **中国大陆无法直接使用**。Anthropic 的服务不对中国大陆开放，claude.ai 和 API 都无法直接注册使用。2025 年 9 月起，Anthropic 还禁止了中国企业控股超过 50% 的公司使用 Claude，不管这家公司注册在哪个国家。**通过第三方中转平台使用 Claude，有账号被封和数据泄露的风险，涉及公司代码和数据时一定要谨慎。**

## 国内能用的同类方案

Claude 最受欢迎的场景是写代码，而国内这几家模型在编程上进步也很快，日常开发基本都能覆盖：

| 公司 | 产品 | 适合的场景 |
|---|---|---|
| 深度求索 | DeepSeek | 推理和编程强，模型开源，API 便宜 |
| 阿里 | 千问 | 有专门的编程模型，模型开源，和阿里云打通 |
| 智谱 | GLM | 编程能力强，提供面向编程工具的包月套餐 |
| 月之暗面 | Kimi | 长文本、Agent 任务 |
| 字节跳动 | 豆包 | App 功能全，有配套的编程工具 TRAE |

这里有一个很实用的点：DeepSeek、GLM、Kimi 等国内模型都提供了兼容 Anthropic 接口格式的地址，**所以在 Claude Code 这类工具里，一般改一下接口地址、API Key 和模型名，就能换成国产模型来用。**

## 时效性提醒

Claude 是更新最快的模型之一，下面这些内容最容易过时：

- **模型版本**：Anthropic 基本一两个月就会发布新模型，Haiku 和 Fable 的版本号现在还落后于 Opus，随时可能更新
- **订阅套餐**：不同套餐能用的模型、用量上限经常调整，Max 和 Ultra 在 2026 年 10 月底就调整过一次
- **API 价格和下线时间**：以 Claude 官方文档的价格页和模型下线公告为准
- **产品功能**：Claude Code、Cowork 这些产品几乎每周都在更新

**建议**：使用前先去 claude.com/pricing 和 Claude 官方文档确认一下。

**相关阅读**：

- [3分钟搞懂GPT系列](../01-gpt/README.md) - Claude 的主要竞争对手
- [3分钟搞懂大语言模型](../../01-basics/04-llm/README.md) - Claude 背后的基本原理
- [3分钟搞懂Token和上下文](../../01-basics/06-token-and-context/README.md) - API 按什么计费
- [3分钟搞懂MCP](../../01-basics/08-mcp/README.md) - Anthropic 提出的工具连接协议
- [3分钟搞懂Computer Use](../../02-core-capabilities/07-computer-use/README.md) - 让 AI 直接操作电脑
- [3分钟搞懂Skills](../../07-agent-engineering/04-skills/README.md) - 给 Agent 装上做事方法
- [3分钟搞懂提示词缓存](../../07-agent-engineering/05-prompt-caching/README.md) - API 省钱最有效的办法

**资料来源**：

- Anthropic，Introducing Claude Opus 5.6 and Claude Sonnet 5.6（2026-12-21，文中跑分对比表出处）：https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6
- Anthropic，Introducing Claude Fable 5.2 and Claude Mythos 5.2（2026-11-09）：https://www.anthropic.com/claude-fable-and-mythos-5-2
- Anthropic，Introducing Claude Opus 5.5（2026-09-22）：https://www.anthropic.com/claude-opus-5-5
- Anthropic，Updating Claude's constitution（2026-12-21）：https://www.anthropic.com/news/updating-claudes-constitution
- Anthropic，IPO 完成公告（2026-11-20）：https://www.anthropic.com/news/ipo-close
- Anthropic，Donating Agent Skills to the Agentic AI Foundation（2026-10-22）：https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation
- Anthropic，Claude's new constitution（2026-01-22）：https://www.anthropic.com/news/claude-new-constitution
- Anthropic，Updating restrictions of sales to unsupported regions（2025-09-04）：https://www.anthropic.com/news/updating-restrictions-of-sales-to-unsupported-regions
- Claude，Pricing（文中价格页截图出处）：https://claude.com/pricing
- Mixed News，"No five-hour limit": Claude's $200 Ultra plan changes how long verified users can work（2026-10）：https://mixed-news.com/en/claude-ultra-verified-no-five-hour-limit-weekly-cap/
- Claude Help Center，Claude Fable models on your plan：https://support.claude.com/en/articles/15424964
- Claude Help Center，Cyber Verification Program：https://support.claude.com/en/articles/14604842
- Claude Help Center，每月 API 积分说明：https://support.claude.com/en/articles/17154008
- Claude Changelog，Claude Duet 结束预览（2026-12-10）：https://claude.com/changelog/claude-duet-out-of-research-preview
- Claude Changelog，Claude Design 并入 Claude（2026-12-01）：https://claude.com/changelog/claude-design-has-moved-into-claude
- Claude API Docs，Model deprecations：https://platform.claude.com/docs/en/about-claude/model-deprecations
- Claude API Docs，Models overview：https://platform.claude.com/docs/en/about-claude/models/overview
- Claude API Docs，Pricing：https://platform.claude.com/docs/en/about-claude/pricing
- Claude（X 官方账号），Claude Sonnet 5.5 发布（2026-09-28）：https://x.com/claudeai/status/2104633140409192757
- VentureBeat，Anthropic launches Claude Haiku 5.5：https://venturebeat.com/technology/anthropic-launches-claude-haiku-5-5-with-90-api-price-reduction-matching-gpt-6-luna
- Orrick，Anthropic Raises $65B Series H at $965B Post-Money Valuation（2026-05）：https://www.orrick.com/en/News/2026/05/Anthropic-Raises-65B-Series-H-at-965B-Post-Money-Valuation
- Wikipedia，Claude (language model)：https://en.wikipedia.org/wiki/Claude_(language_model)
- Wikipedia，Claude Mythos：https://en.wikipedia.org/wiki/Claude_Mythos

---

← 上一篇：[3分钟搞懂GPT系列](../01-gpt/README.md) ｜ [返回目录](../README.md) ｜ 下一篇：[3分钟搞懂Gemini](../03-gemini/README.md) →
