# 3分钟搞懂DeepSeek

> ⭐入门 · 阅读时间 3分钟 · 更新于 2026-11-29
>
> DeepSeek 靠幻方量化的钱和显卡起步，先用低价 API 掀起价格战，再用 R1 让英伟达一天蒸发 5890 亿美元。2026 年它打破不融资的惯例，两轮融了 1500 多亿元并准备上市。本文按几次关键选择讲清这家公司。

## 一句话定义

**DeepSeek（深度求索）**是一家位于杭州的大模型公司，2023 年 7 月由量化私募**幻方量化**孵化成立，创始人是**梁文锋**。它主要做三件事：训练通用大模型，并把模型权重用 MIT 许可证免费开放；以很低的价格向开发者出售 API；再用自家的模型做聊天 App 和 AI Agent 工具。

大多数人认识 DeepSeek，是因为 2025 年 1 月的推理模型 R1：效果接近当时 OpenAI 最强的 o1，训练花的钱却少得多，还能免费下载。不过到了 2026 年，这家公司已经和当年不太一样了：它第一次接受外部融资，两轮加起来融了 1500 多亿元，正在准备上市。

## 钱和显卡，一开始就是幻方给的

DeepSeek 和其他大模型创业公司最大的区别，在于它的起点。

幻方量化是梁文锋在 2015 年参与创办的量化私募，主要用数学模型和计算机来做股票交易，很早就在 AI 上投入了大量算力。据暗涌 Waves 的报道，幻方在 2021 年前后建成了自己的超算集群“萤火二号”，投入约 10 亿元，搭载了约 1 万张英伟达 A100 显卡。当时业内普遍认为，1 万张 A100 是自己训练大模型的门槛，国内能拿出这么多显卡的公司不超过 5 家。

2022 年底 ChatGPT 出来之后，很多创业公司要先融资、再买卡、再招人，而幻方手里已经有了显卡和钱。2023 年 4 月幻方宣布要做通用人工智能，同年 7 月成立了深度求索。

有了这个起点，DeepSeek 就可以做一些其他创业公司很难做的选择：

- **不着急融资**。在 2026 年之前，它一直没有接受外部投资，研发费用主要来自幻方。
- **不着急做应用赚钱**。梁文锋在 2024 年的访谈里说，DeepSeek 的目标还是研究通用人工智能，而不是先做产品变现。
- **招人偏向年轻的应届生**。团队里很多人是国内高校刚毕业的学生，没有海外大厂的工作经历。

这些选择的好处是公司可以只看技术，不用为了下一轮估值去追热点；代价是它的产品和市场推广一直比较弱，这一点后面会讲到。

## 2024 年，先把 API 价格打了下来

在 R1 之前，DeepSeek 在国内开发者圈子里出名，是因为一次降价。

2024 年 5 月，DeepSeek 发布了 V2 模型，API 价格定在每百万 token 输入 1 元、输出 2 元，不到当时 GPT-4 Turbo 的五十分之一。V2 用了 DeepSeek 自己设计的**混合专家（MoE）**架构和 **MLA** 注意力机制，每次计算只动用一小部分参数，推理时要存的缓存也小得多，所以成本确实可以压到这么低。

这次降价直接引发了国内的大模型价格战：几周之内，字节、阿里、百度、智谱都宣布大幅降价，有的模型干脆免费。对开发者来说，调用大模型的成本从那时起降了一个数量级。

梁文锋在当年 7 月接受暗涌采访时说，他们并不是故意要打价格战，而是按成本来定价，原则是“不贴钱，也不赚取暴利”。他在同一次采访里还谈到了开源：在颠覆性的技术面前，闭源形成的护城河是短暂的。这两句话基本概括了 DeepSeek 后来的打法：**价格按成本定，模型权重开放**。

![开放模型权重向开发者、本地部署和应用生态扩散](images/03-framework-open-ecosystem.png)

## R1 为什么让英伟达一天跌掉 5890 亿美元？

2025 年 1 月 20 日，DeepSeek 发布推理模型 **R1**。它在数学、编程等测试上的成绩和 OpenAI 的 o1 基本持平，而且有三点让它迅速出圈：回答前会把完整的思考过程显示出来；权重用 MIT 许可证开放，任何公司都能拿去部署和商用；作为底座的 V3 模型，技术报告里写的训练成本只有约 557.6 万美元。

![DeepSeek-R1 与 OpenAI o1 在六项测试上的得分对比](images/01-r1-benchmark.jpg)
*图注：DeepSeek 在 R1 的 GitHub 项目页里公布的跑分对比图。斜线柱是 DeepSeek-R1，深灰色柱是当时 OpenAI 最强的 o1（1217 版），其余依次是 R1 的 32B 蒸馏版、o1-mini 和作为底座的 V3。六组测试从左到右分别是：美国数学邀请赛 AIME 2024、编程竞赛 Codeforces（按超过多少比例的人类选手计算）、研究生水平科学问答 GPQA Diamond、数学题 MATH-500、综合知识 MMLU、修复真实代码问题的 SWE-bench Verified。可以看到除了 GPQA Diamond 比 o1 低 4.2 分，其余五项的差距都在 1 分以内，AIME、MATH-500 和 SWE-bench 上 R1 还略高一点。这是 DeepSeek 自己公布的成绩。*

不到一周，DeepSeek App 就登上了美国 App Store 免费榜第一，超过了 ChatGPT。1 月 27 日，美股开盘后英伟达股价下跌约 17%，一天之内市值蒸发约 5890 亿美元，是美股历史上单日市值蒸发最多的一次。

市场的担心是这样的：如果用几百万美元的训练成本就能做出接近顶级水平的模型，那 AI 公司可能就不需要买那么多显卡了。不过英伟达的股价在之后几个月里又涨了回来，一个常见的解释是：模型越便宜，用的人就越多，整体需要的算力反而在增加。但这次下跌确实让全球重新评估了中国模型的水平，也让“少花钱也能做强模型”这条路线得到了验证。

学术界也认可了这项工作。2025 年 9 月，R1 的论文发表在 Nature 上，是第一个经过顶级期刊同行评审的主流大模型；同年 12 月，梁文锋入选了 Nature 年度十大科学人物（Nature's 10）。

## 557 万美元，并不是 DeepSeek 花的全部的钱

这是关于 DeepSeek 最容易被误解的一个数字。

557.6 万美元的算法是：V3 最后一轮正式训练用了约 278.8 万个 H800 显卡小时，按每小时 2 美元的租用价格折算。DeepSeek 在技术报告里也写明了，这个数字**只算了最后一次正式训练**，不包括前期的研究、反复试错的实验，也不包括买显卡、建机房和发工资的钱。

![DeepSeek-V3 技术报告中的训练成本表](images/02-v3-training-cost-table.jpg)
*图注：DeepSeek-V3 技术报告里的表 1，557.6 万美元就出自这里。表格把正式训练分成三段：预训练（Pre-Training）用了 266.4 万个 H800 显卡小时、上下文扩展（Context Extension）用了 11.9 万个、后训练（Post-Training）用了 0.5 万个，合计 278.8 万个；表下的说明写着“假设 H800 的租用价格是每显卡小时 2 美元”，所以第二行的美元金额都是按租用价格折算出来的，并不是实际花掉的钱。*

如果把这些都算上，金额要大得多。半导体研究机构 SemiAnalysis 在 2025 年初估算，DeepSeek 背后大约有 5 万张英伟达 Hopper 系列显卡，在服务器上的投入约 16 亿美元。这是第三方的估算，DeepSeek 没有公开过自己的硬件规模，但量级上可以说明问题。

可以用盖房子来理解：557 万美元相当于最后一次施工的人工和材料费，而买地、设计图纸、之前推倒重来的几栋样板房，都没有算在里面。所以更准确的说法是：**DeepSeek 用更聪明的方法，让一次正式训练的成本降到了同行的几分之一**，而不是“几百万美元就能做出一家顶级 AI 公司”。

![训练效率：以更少计算资源接近同一终点](images/01-comparison-training-efficiency.png)

## 模型火了，App 用户却没有留住

R1 之后，DeepSeek 的模型一直在更新：2025 年 8 月把通用模型和推理模型合成了一个，用“思考模式”来切换；2026 年 4 月发布 V4，上下文扩到 100 万 token，发布当天就完成了华为昇腾芯片的适配；9 月又推出了新一代架构的 V4.1-Flash，官方称它的跑分已经超过了上一代的大号模型。

但 App 的用户数并没有跟着涨。QuestMobile 的数据显示，2026 年 9 月 DeepSeek App 的月活约为 1.23 亿，比去年同期下降了 15.2%，排在字节的豆包（4.19 亿）和阿里的千问（1.58 亿）后面。

原因并不复杂：豆包有抖音、剪映这些 App 导流，千问接入了淘宝、支付宝、高德，可以直接帮用户办事；而 DeepSeek 很少投放广告，App 的功能也一直比较简单。2025 年初很多人是因为好奇才下载的，好奇心过去之后，如果没有足够的理由每天打开，用户自然会流失。

DeepSeek 在产品上真正有起色的，反而是面向开发者的工具。2026 年 8 月上线的开源 Agent 工具 **DeepSeek Harness**，可以让模型自己调用工具、执行多步骤的任务，到 11 月 4 日，使用官方 API 的日活用户已经达到 154 万。这和 DeepSeek 一贯的定位是一致的：它更擅长服务开发者和企业，而不是和大厂抢普通用户。

## 2026 年，开始融资和准备上市

成立后的前三年，DeepSeek 一直没有接受外部融资。2026 年这个惯例被打破了：

| 时间 | 事件 | 关键数字 |
|------|------|------|
| 2026 年 6 月 | 完成首轮外部融资 | 约 510 亿元，梁文锋本人出资约 200 亿元，腾讯、宁德时代、网易、京东、IDG 和国家人工智能产业投资基金等参与 |
| 2026 年 7 月 | 彭博社报道 DeepSeek 开始筹备上市 | 计划在 A 股科创板上市，最快 2027 年挂牌 |
| 2026 年 11 月 | 完成第二轮融资的工商变更 | 据证券时报报道，募资 1000 亿到 1055 亿元，投后估值约 6155 亿元 |

两轮融资加起来超过 1500 亿元，按彭博亿万富翁指数 11 月的估算，梁文锋的身家达到了约 550 亿美元，成为全球最富有的 AI 模型公司创始人。首轮融资的估值，各家媒体给出的数字从 3300 亿元到 4000 亿元不等，DeepSeek 自己没有公布过。

融了这么多钱，梁文锋仍然握着公司的控制权，靠的是投资方式的设计。据路透社报道，外部投资人要通过梁文锋控制的**有限合伙企业**来间接投资，没有投票权，并且有 5 年的锁定期，期间不能退出。工商信息显示，第二轮投资人进入的合伙企业“杭州程砚”，持有 DeepSeek 约 17% 的股份，它的普通合伙人也由梁文锋控制的公司担任。

DeepSeek 没有公开解释过为什么改变主意开始融资。一个可能的原因是，训练下一代模型需要的算力越来越贵，单靠幻方的利润已经不够了；另一个原因是，在高端显卡进口受限的情况下，公司需要更多的钱去适配和采购国产芯片。这两点都是根据行业情况做的推测。

对开发者来说，控制权集中在创始人手里，意味着 DeepSeek 要不要继续开放权重、API 怎么定价，主要还是梁文锋说了算，外部投资人很难推动公司为了尽快赚钱而改变方向。不过上市之后要定期公布财报，盈利的压力会比现在大，这一点还需要看后续的发展。

## DeepSeek 和其他中国 AI 公司有什么不同？

把 DeepSeek 放在国内 AI 公司里对比，它的特点会更清楚：

| 对比 | DeepSeek | 字节、阿里、腾讯等大厂 | 智谱、MiniMax、月之暗面等创业公司 |
|------|------|------|------|
| 钱从哪来 | 前三年靠幻方，2026 年开始融资 | 主营业务的利润 | 多轮外部融资，部分已上市 |
| 用户入口 | 自家 App，没有其他产品导流 | 抖音、淘宝、微信等超级 App 导流 | 自家 App 为主 |
| 开放权重 | 旗舰模型基本都开放，MIT 许可证 | 阿里、腾讯开放较多，字节以闭源为主 | 大多开放，但最新的旗舰有时会晚一些再开放 |
| 主要收入 | API 调用 | 云服务、广告、电商等 | API、订阅和企业私有化部署 |

从这张表可以看出，DeepSeek 在模型层的影响力，和它在用户入口、商业收入上的位置并不匹配。它对行业最大的影响有两个：一是把 API 价格压到了很低的水平，其他公司只能跟着降价；二是证明了开放权重的模型也能做到第一梯队，后来国内多家公司的旗舰模型陆续开放了权重，和这条路被验证有很大关系。

## DeepSeek 面临哪些争议和限制？

**蒸馏的指控**。“蒸馏”是指用一个强模型的回答，去训练另一个模型。2026 年 2 月，OpenAI 在给美国众议院中国问题特别委员会的备忘录里，指控 DeepSeek 的员工绕过访问限制，批量获取 OpenAI 模型的输出来训练自己的模型；同月 Anthropic 也发文称，DeepSeek、月之暗面和 MiniMax 通过大量虚假账号调用 Claude，其中 DeepSeek 相关的对话有 15 万多次，是三家里最少的。这些都是对手公司的单方面说法，截至目前 DeepSeek 没有公开回应。需要注意的是，R1 论文通过了 Nature 的同行评审，MoE、MLA 这些架构上的创新也都公开了细节，所以说 DeepSeek 是“山寨 ChatGPT”并不准确；但蒸馏的争议目前也没有定论。

**海外的使用限制**。出于数据安全的考虑，意大利在 2025 年 1 月封禁了 DeepSeek 的 App，韩国、澳大利亚、中国台湾等地先后禁止政府部门在公务设备上使用，美国国土安全部也在 2026 年 10 月要求联邦机构把 DeepSeek 从系统中移除。如果你的产品要出海，用官方 API 之前要先确认目标市场的规定；而开放权重的模型可以部署在自己的服务器上，数据不会传到 DeepSeek，这也是很多海外公司选择的用法。

**算力仍然是短板**。DeepSeek 在 V4 发布时承认，受高端算力限制，大号的 V4-Pro 服务能力十分有限，要等华为昇腾 950 超节点批量上市后才会大幅降价。2026 年 11 月，英伟达又表示已经停止向中国发货 H200 显卡。对需要稳定服务的业务来说，最好准备一个备用模型。

**对创始人的依赖很重**。梁文锋很少公开露面，公司的重大决策高度集中在他一个人身上。这让 DeepSeek 可以长期坚持自己的路线，但外界也很难提前判断它的方向会不会变。

## 时效性提醒

DeepSeek 的变化很快，下面这些信息最容易过时：

- **上市进度**：招股书的递交时间、上市地点和估值，都要以正式公告为准
- **模型版本**：官方已经预告了 V4.1-Pro，但还没有正式发布
- **海外限制**：各国对 DeepSeek 的政策还在调整，美国、欧洲都可能有新的规定
- **融资数字**：两轮融资的金额和估值大多来自媒体报道和工商信息，DeepSeek 自己没有公开确认

💬 **互动话题**：DeepSeek 前三年坚持不融资，2026 年一下子融了 1500 多亿元还准备上市。你觉得上市之后，它还会像现在这样坚持低价和开放权重吗？

📖 **相关阅读**：

- [3分钟搞懂DeepSeek模型](../../03-models/06-deepseek-models/README.md) - 模型篇：V4.1 怎么选、为什么便宜、怎么调用 API
- [3分钟搞懂推理模型](../../04-advanced/01-reasoning-models/README.md) - R1 背后的「先思考再回答」是怎么回事
- [3分钟搞懂开源大模型](../../03-models/14-open-source-llm/README.md) - 开放权重模型的整体格局
- [3分钟搞懂中国AI公司版图](../10-china-ai-landscape/README.md) - DeepSeek 在国内 AI 行业里的位置
- [3分钟搞懂英伟达](../09-nvidia/README.md) - 被 R1 带崩一天的芯片公司，以及它为什么很快涨了回来

**资料来源**：

- DeepSeek-AI，DeepSeek-V3 Technical Report（文中训练成本表出处，表 1）：https://arxiv.org/abs/2412.19437
- DeepSeek-R1 GitHub 项目页（文中跑分对比图出处，MIT 许可证）：https://github.com/deepseek-ai/DeepSeek-R1
- Nature，DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning（2025-09）：https://www.nature.com/articles/s41586-025-09422-z
- Nature，Nature's 10: Ten people who shaped science in 2025：https://www.nature.com/articles/d41586-025-03848-1
- DeepSeek API 文档，更新日志：https://api-docs.deepseek.com/updates/
- DeepSeek，DeepSeek-V4 Preview Release（2026-04-24）：https://api-docs.deepseek.com/news/news260424/
- DeepSeek，DeepSeek-V4.1-Flash 发布公告（2026-09-10）：https://api-docs.deepseek.com/zh-cn/news/news260910
- 暗涌 Waves（经 36 氪），揭秘 DeepSeek：一个更极致的中国技术理想主义故事（2024-07）：https://www.36kr.com/p/2872793466982535
- 暗涌 Waves 两次访谈的英文译文：https://www.chinatalk.media/p/deepseek-ceo-interview-with-chinas
- KrASIA，LLM prices hit rock bottom in China as Alibaba Cloud enters the fray（2024-05）：https://kr-asia.com/llm-prices-hit-rock-bottom-in-china-as-alibaba-cloud-enters-the-fray
- 彭博社，Nvidia's $589 Billion DeepSeek Rout Is Largest in Market History（2025-01-27）：https://www.bloomberg.com/news/articles/2025-01-27/asml-sinks-as-china-ai-startup-triggers-panic-in-tech-stocks
- TechCrunch，DeepSeek displaces ChatGPT as the App Store's top app（2025-01-27）：https://techcrunch.com/2025/01/27/deepseek-displaces-chatgpt-as-the-app-stores-top-app
- Tom's Hardware（引述 SemiAnalysis），DeepSeek reportedly has 50,000 Nvidia GPUs and spent $1.6 billion on buildouts：https://www.tomshardware.com/tech-industry/artificial-intelligence/deepseek-might-not-be-as-disruptive-as-claimed-firm-reportedly-has-50-000-nvidia-gpus-and-spent-usd1-6-billion-on-buildouts
- 36 氪（引述 QuestMobile 2026 年 9 月数据）：https://eu.36kr.com/zh/p/4033570288948355
- 澎湃新闻，DeepSeek Harness 首次披露：日活用户超 150 万：https://www.thepaper.cn/newsDetail_forward_34418447
- 新浪科技，DeepSeek 以 4000 亿元估值完成首轮外部融资：510 亿元到账（2026-06-18）：https://finance.sina.com.cn/tech/digi/2026-06-18/doc-inicttam3715605.shtml
- 钛媒体，DeepSeek 首轮融资超 500 亿元，梁文锋自掏 200 亿：https://www.tmtpost.com/8030710.html
- 第一财经，DeepSeek 千亿融资落地？31 家出资方浮出水面：https://www.yicai.com/news/103446689.html
- 芯智讯（引述 The Information），DeepSeek 融资 1055 亿，投后估值 6155 亿：https://www.sohu.com/a/1095692217_128469
- 彭博社，DeepSeek Is Said to Prepare for IPO Filing as Soon as This Year（2026-07-14）：https://news.bloomberglaw.com/antitrust/deepseek-is-said-to-prepare-for-ipo-filing-as-soon-as-this-year
- 彭博社，DeepSeek Founder Is Worth $55 Billion After Latest Fundraising（2026-11-23）：https://www.bloomberg.com/news/articles/2026-11-23/deepseek-founder-is-worth-55-billion-after-latest-fundraising
- 路透社（经雅虎财经），OpenAI says China's DeepSeek trained its AI by distilling US models, memo shows（2026-02）：https://finance.yahoo.com/news/openai-accuses-deepseek-distilling-us-221629899.html
- Anthropic，Detecting and preventing distillation attacks（2026-02-23）：https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks
- Al Jazeera，Which countries have banned DeepSeek and why?（2025-02-06）：https://www.aljazeera.com/news/2025/2/6/which-countries-have-banned-deepseek-and-why
- TechCrunch，US orders federal agencies to remove China's DeepSeek AI from their systems（2026-10-20）：https://techcrunch.com/2026/10/20/us-orders-federal-agencies-to-remove-chinas-deepseek-ai-from-their-systems/

---

⬅️ 上一篇：[3分钟搞懂百度AI](../14-baidu-ai/README.md) ｜ [📚 返回目录](../README.md) ｜ 下一篇：[3分钟搞懂智谱(GLM)](../16-zhipu/README.md) ➡️
