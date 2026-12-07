# 3分钟搞懂Mistral AI

> ⭐⭐中级 · 阅读时间 3分钟 · 更新于 2026-11-27
>
> Mistral AI 是欧洲最有代表性的大模型公司，估值超过 210 亿欧元。本文讲它从开源小模型做到 1 万亿参数 Large 4、协议为什么收紧、怎么靠企业和政府赚钱、为什么开始自建算力，以及“主权 AI”到底在争什么。

## 一句话定义

Mistral AI 是一家 2023 年在巴黎成立的大模型公司，坚持开放模型权重，主要把模型卖给需要“数据留在欧洲、系统自己能掌控”的企业和政府。

它在欧洲的分量，可以用一个比方来理解：**一个国家就算进口粮食更便宜，也要保留自己种粮的能力**。因为一旦断供或者涨价，进口方几乎没有办法。现在主流的大模型基本都来自美国公司，数据要出境，规则和价格也由别人来定，对隐私法规严格、又重视数据主权的欧洲来说，这个处境很难接受。Mistral 就是欧洲那块“自己的地”，这也是它能拿到远超一般创业公司的关注和资源的原因。

## 三个大厂研究员出来创业，第一步就开放权重

Mistral 的三位创始人都毕业于巴黎综合理工学院：CEO Arthur Mensch 之前在 Google DeepMind 工作，Guillaume Lample 和 Timothée Lacroix 之前在 Meta 做大模型研究。

公司成立几个月后，2023 年 9 月发布了第一个模型 Mistral 7B，用的是 **Apache 2.0 协议**。这是一种非常宽松的开源协议，权重可以直接下载，改了以后拿去商用也几乎没有限制。Mistral 7B 体积小、效果扎实，成了很多人在自己电脑上部署大模型的第一选择。后来的 Mixtral 又把 **MoE 架构**（混合专家，每次只调用一部分参数来省算力）带进了开源社区的主流视野。

对一家新公司来说，这一步很关键：它没有 OpenAI 那样的用户量，开放权重是最快让全世界开发者用起来、建立口碑的办法。

## 开源做到了 1 万亿参数，但协议收紧了一步

到 2026 年，Mistral 的模型线已经很长，主力是这几类：

| 类别 | 代表模型 | 说明 |
|------|---------|------|
| 旗舰 | Mistral Large 4 | 约 1 万亿参数，每次激活约 520 亿，能看图 |
| 上一代旗舰 | Mistral Large 3（2025 年 12 月） | 6750 亿参数的 MoE 模型，Apache 2.0 协议 |
| 小模型 | Ministral 3（3B / 8B / 14B） | 能在个人电脑、手机这类设备上运行 |
| 编程 | Devstral 2 | 专门写代码的模型，同样开放权重 |
| 其他 | Voxtral 3（语音）、OCR、Timestral（时间序列预测）等 | 面向具体任务的专用模型 |

**Mistral Large 4** 是它目前最大的模型，外号叫“Le Chonk”（法语冠词加英文俚语，意思是“大块头”）。它 10 月 6 日先上线预览版，10 月 29 日正式在 Hugging Face 上开放权重。按 Mistral 官方的说法，它是在自己欧洲的数据中心里，用 3800 张英伟达 Grace Blackwell GPU 从头训练出来的。API 价格是每百万 token 输入 0.70 美元、输出 2.10 美元。

值得注意的变化在协议上。Large 3 还是 Apache 2.0，而 Large 4 换成了 Mistral 自己的 **Ecosystem Open-Weight 协议**，官方称它是“修改版的 MIT 协议”：个人和企业照样可以免费使用、修改、微调，也可以拿去做商业产品；但如果你是把模型做成托管服务、卖给第三方调用的公司（也就是常说的 MaaS，模型即服务），就要先和 Mistral 单独签商业授权。

![Large 4 新协议下三种用法：自己部署和做进自家产品可以免费用，托管卖给别人要先签商业授权](images/03-flowchart-license-who-signs.jpg)

这个变化可以这样理解：对大多数开发者和企业来说，自己部署、自己用，基本没有区别；被限制的主要是云厂商和 API 转售平台。原因也不难推测：Mistral 自己要靠 API 和私有部署赚钱，如果别的云平台直接拿它花大价钱训练的模型来卖，它就是在给对手提供产品。所以严格来说，Large 4 是**“开放权重”而不是“开源”**，它的协议也没有通过开源组织 OSI 的认证。这也是现在很多开源模型公司共同的走向：权重继续开放，换取影响力；商业授权收紧一点，保住收入。

## 收入主要来自企业和政府，卖的是“可控”

Mistral 的收入重心不在个人用户，而在企业和公共部门的定制部署。2026 年 2 月，Mensch 公开表示公司的年化收入已经超过 4 亿美元，一年前只有 2000 万美元左右；他给出的目标是 2026 年底突破 10 亿美元。需要注意的是，“年化收入”是用最近一个月的收入乘以 12 估算的，不是经过审计的全年营收。

它的卖点，是美国公司很难提供同等条件的那部分：

| 客户顾虑 | Mistral 的做法 |
|---------|--------------|
| 数据不能出境 | 部署在欧洲境内，甚至客户自己的机房 |
| 要符合欧盟法规 | 公司和数据中心都在欧盟法律管辖范围内 |
| 不想被单一供应商锁定 | 权重开放，换供应商时模型也能带走 |
| 涉及国防、能源等敏感领域 | 本土供应商，政治上更容易被接受 |

几个有代表性的客户和合作：

- **法国军方**：2026 年 1 月，法国国防部和 Mistral 签了框架协议，国防部下属的各部门都可以使用它的模型，而且系统运行在法国本土的基础设施上
- **大企业**：空客、ASML、汇丰银行都是它的客户，Mistral 称已经服务了超过 125 家全球企业，业务覆盖 20 个国家
- **产业投资方**：2025 年 9 月 C 轮由光刻机巨头 ASML 领投；2026 年 9 月 30 亿欧元的 D 轮由三星电子领投，投后估值超过 210 亿欧元，是欧洲科技公司史上规模最大的一笔股权融资

所以“主权 AI”落到商业上，**卖的不只是模型能力，还有可控性**：数据放在哪、出了问题找谁、明年会不会被断供，这些客户心里都能有底。

## 不只做模型，开始自己建算力和云

如果只做模型，算力还是要从美国的云厂商那里租，“主权”就只做到了一半。所以 Mistral 这两年把很多钱花在了底层：

- **2026 年 2 月**，完成第一笔收购，买下巴黎的云平台创业公司 Koyeb，用来加强自己的 AI 云服务 Mistral Compute
- **2026 年 3 月**，通过债务融资拿到 8.3 亿美元，在巴黎附近建数据中心；同期还宣布在瑞典投资 12 亿欧元建数据中心
- **2026 年 8 月**，提出到 2030 年建成最多 1 吉瓦算力的目标，并推出可以指定欧洲或美国机房的推理服务

最能说明这个变化的是和微软的关系。2024 年初，微软是以投资方的身份入股 Mistral 的；到了 2026 年 7 月，双方签下数十亿美元的协议，变成了**微软反过来使用 Mistral 在欧洲的 GPU 算力**，Azure 的客户也可以直接用 Mistral 在法国的数据中心。Large 4 能在自己的机房里从头训练出来，也是这套投入的结果。

![Mistral 从只做模型补上算力和云服务，微软也从 2024 年的投资方变成 2026 年的算力客户](images/04-framework-model-compute-cloud.jpg)

这条路的好处是，Mistral 从“卖模型的公司”变成了“模型 + 算力 + 云”都能提供的供应商，在欧洲客户眼里更像一个完整的替代方案；代价是建数据中心非常烧钱，公司要背上债务，也要和自己原来的合作伙伴在云业务上竞争。

## 个人用户能用的部分：从 Le Chat 到 Vibe

Mistral 原来的聊天助手叫 Le Chat，2026 年 5 月 28 日改名为 **Vibe**，从聊天助手升级成了能干活的 AI Agent，原来的账号、聊天记录和订阅都保留了下来，网址也还是 chat.mistral.ai。

Vibe 主要有两种用法：**Work 模式**可以连接邮箱、日历、Slack 等工具，帮你处理多步骤的任务；**Code 模式**可以帮你写代码，一直做到提交 PR，有命令行、VS Code 插件和网页版。9 月又把聊天和 Work 合并成了一个界面，原来的“智能体”改成了“技能（Skills）”，深度研究也变成了其中一项技能；11 月 17 日推出了 macOS 和 Windows 的桌面版，Work 和 Code 两种模式可以在一个窗口里用，也能直接处理本地的文件和代码仓库。

| 套餐 | 价格 | 适合谁 |
|------|------|--------|
| Free | 免费 | 日常简单问答 |
| Pro | $14.99/月 | 复杂任务、深度推理、写代码 |
| Team | $24.99/人/月 | 团队共享空间 |
| Enterprise | 定制价格 | 私有部署、定制训练 |

一个好消息是：开发者在 Mistral Studio 上调用 API，有免费的 Experiment 套餐，可以用来测试和做原型。

## 夹在中美之间，Mistral 的短板在哪？

Mistral 这两年的发展很快，但它面对的压力也很实在。

**资源差距**：210 亿欧元的估值在欧洲是第一，但和美国头部 AI 公司动辄几千亿美元的估值、几百亿美元的单轮融资相比，仍然不在一个量级。训练前沿模型最缺的就是钱和算力，这个差距会直接体现在模型上。

**两面受压**：能力上要追美国的闭源模型，性价比上又要面对 DeepSeek、Qwen、Kimi、GLM 这些中国开源模型。Mistral 在发布 Large 4 时公布的对比数据，正好能看出它所处的位置：在 Surge 组织的代码盲测里，评审在不知道是哪个模型的情况下二选一，Large 4 对 GLM-5.3 和 Kimi K3 的胜率都是 64%，对 DeepSeek V4.1 Flash 是 56%；但对上 Anthropic 的 Claude Opus 5.5，胜率只有 22%。

![Surge Code 代码盲测中 Mistral Large 4 与其他模型的胜率对比](images/01-surge-code-win-rate.jpg)
*图注：Mistral 官方在 Large 4 开放权重公告里公布的 Surge Code 盲测结果。橙色是评审更喜欢 Large 4 回答的比例，灰色是更喜欢对手的比例，中间虚线是 50%。数据由 Mistral 自己发布，截至写这篇时还没有第三方复测。*

在浏览网页找信息的 BrowseComp 测试上，Large 4 是 84.5 分，比 GLM-5.3 和 DeepSeek 略高，但 Kimi K3 的 91.2 分仍然领先。也就是说，就算拿 Mistral 自己挑的测试来看，它和中国开源模型也只是互有胜负，和美国最强的闭源模型之间还有明显的差距。

![BrowseComp 测试中 Mistral Large 4 与中国开源模型的得分对比](images/02-browsecomp.jpg)
*图注：同一篇公告里的 BrowseComp 得分。最左边的“Early Mistral Large SFT checkpoint”是 Large 4 训练早期的版本，不是对外发布的预览版。*

它给自己的定位，是“既不是美国的闭源模型，也不是中国的开源模型”的第三种选择，这在欧洲政企客户那里是加分项，但在全球开发者那里，大家还是会先比效果和价格。

**能力越强，安全压力也越大**：Large 4 在编程和网络安全任务上表现很突出，Mistral 自己在开放权重时也公开说明，测试中看到它有被用于真实网络攻击的潜在风险，正在相应加强防护措施，并且只把专门的网络安全版本提供给经过严格审核的合作方。开放权重的模型一旦发布就收不回来，这是所有开源模型公司都要面对的问题。

**市场规模**：欧洲的科技消费市场比美国小，个人用户的付费规模有限，这也是它把重心放在企业和政府的原因之一。

外界常有一种说法，认为 Mistral 是靠政策保护活着的。这个说法不太准确：它的开源模型在全球开发者社区里有真实的口碑，年化收入已经超过 4 亿美元，投资方里也有三星、ASML 这样的产业巨头。政策和地缘是它最大的依仗，但不是唯一的支撑。反过来说，如果技术差距持续拉大，只靠政策也很难长期撑下去。

## “主权 AI”到底在争什么？

2026 年 5 月，Mensch 在法国国民议会上说，法国不应该成为美国的“附庸国”，包括不应该在军队里使用外国的 AI。这句话背后的判断是：**AI 会像电力和芯片一样成为基础设施，而基础设施不能完全依赖别的国家。**

不过，主权 AI 并不等于每个国家都要从头训练一个前沿大模型。训练一个 Large 4 级别的模型，需要几千张最新的 GPU 和大量资金，大多数国家都做不到。更现实的做法，是拿开放权重的模型做本地化和私有部署：模型文件下载到自己的机房，数据不出境，就算原厂哪天停止服务，已经部署的系统也照样能用。

![动画：外部 API 的粮车被“停供”栏杆拦住，标着“开放权重”的自家粮仓拉开门照样出粮](images/01-granary-cutoff.gif)

这也是 Mistral 坚持开放权重的另一层意义：它不只是在卖自己的模型，也是在给没有能力自己训练的国家和企业提供一个可以掌控的选择。从这个角度看，Large 4 协议收紧的条款只针对转售的云厂商，没有限制自己部署的用户，也正好对得上它“主权”的定位。

## 在国内怎么用 Mistral 的模型？

Vibe 没有面向国内用户提供服务，但 Mistral 的开放权重模型可以直接从 Hugging Face 下载。如果想在自己电脑上体验，可以用 Ollama 运行 Ministral 3 这类小模型，对显卡和内存的要求比较友好。Large 4 就不适合个人部署了，官方给出的部署示例是一台装了 8 张 GPU 的服务器，更适合企业在自己的机房里使用。

如果你只是想找好用的开源模型，国内的 **DeepSeek、Qwen（通义千问）、智谱 GLM、Kimi** 也都开放了权重，中文能力会更好，国内访问和部署也更方便，会更适合大多数国内用户。Mistral 更值得关注的地方在于，它的打法给“开放权重 + 企业私有部署 + 自建算力”这条路提供了一个可以参考的样本。

## 时效性提醒

以下信息变动比较快：

- Large 4 的完整技术报告还没有发布，跑分大多是 Mistral 自己公布的，第三方评测还在陆续出来
- 收入数据来自 CEO 的公开表态和第三方机构的估算，不是经过审计的财务数据，仅供参考
- Vibe 的功能和套餐几个月就会调整一次，桌面版的 Linux 版本还没有推出
- 欧盟的 AI 监管框架还在细化，合规要求也在持续变化

建议以 Mistral 官网和它在 Hugging Face 上的模型页面为准。

> 官网：https://mistral.ai
> Vibe：https://chat.mistral.ai

💬 **互动话题**：Mistral Large 4 开放了权重，但要求云厂商转售前先签商业授权。你觉得这还算“开源”吗？如果你在选模型，这个条款会影响你的选择吗？

📖 **相关阅读**：

- [3分钟搞懂开源大模型](../../03-models/14-open-source-llm/README.md) - 开源和开放权重的区别，以及开源模型的整体格局
- [3分钟搞懂AI监管政策](../../08-business-ethics/06-ai-regulation/README.md) - 欧盟 AI 法案对 Mistral 的影响
- [3分钟搞懂中国AI公司版图](../10-china-ai-landscape/README.md) - Mistral 在性价比上最直接的对手们
- [3分钟搞懂Meta AI](../04-meta-ai/README.md) - 两位联合创始人的老东家
- [3分钟搞懂智谱](../16-zhipu/README.md) - 同样走“开源 + 企业服务”路线的国内公司
- [3分钟搞懂Ollama](../../07-dev-tools/11-ollama/README.md) - 在自己电脑上运行 Mistral 的小模型

**资料来源**：

- Wikipedia，Mistral AI 词条（公司时间线、模型列表、融资和收购历史）：https://en.wikipedia.org/wiki/Mistral_AI
- Wikipedia，Mistral Vibe 词条（改名、9 月界面调整、桌面版）：https://en.wikipedia.org/wiki/Mistral_Vibe
- Mistral 官方，发布 Mistral Large 4 预览版：https://mistral.ai/news/mistral-large-4/
- Mistral 官方，Mistral Large 4 开放权重（协议、价格、训练算力、网络安全说明；文中两张跑分图截自此页）：https://mistral.ai/news/mistral-large-4-oss/
- Mistral 官方，30 亿欧元 D 轮融资：https://mistral.ai/news/mistral-makes-sovereign-open-weight-ai-to-frontier/
- Mistral 官方，区域推理服务与 1 吉瓦算力计划：https://mistral.ai/news/regional-inference-open-models-new-compute/
- Mistral 官方，Le Chat 升级为 Vibe：https://mistral.ai/news/vibe-agent/
- TechCrunch，Mistral 发布 Large 4：https://techcrunch.com/2026/10/06/mistrals-new-1t-model-aims-to-leapfrog-closed-and-open-rivals/
- CNBC，Mistral 新模型对标中国开源模型：https://www.cnbc.com/2026/10/06/mistral-ai-model-le-chonk.html
- Euronews，三星领投 30 亿欧元 D 轮融资：https://www.euronews.com/2026/09/08/mistral-ai-raises-record-3-billion-in-samsung-led-funding-round
- TechCrunch，Mistral 收购 Koyeb：https://techcrunch.com/2026/02/17/mistral-ai-buys-koyeb-in-first-acquisition-to-back-its-cloud-ambitions
- SiliconANGLE，Mistral 与微软签下数十亿美元算力协议：https://siliconangle.com/2026/07/21/mistral-ai-strikes-multibillion-dollar-deal-microsoft-build-azure-infrastructure-europe/
- TechRepublic，Mistral 获法国国防部框架协议：https://www.techrepublic.com/article/news-mistral-french-military-ai-deal/
- Siècle Digital，Mistral 融资 8.3 亿美元建法国数据中心：https://siecledigital.fr/2026/03/31/mistral-ai-leve-830-millions-pour-batir-son-datacenter-francais/
- Mobile World Live，Mistral 在瑞典投资 12 亿欧元：https://www.mobileworldlive.com/ai-cloud/mistral-commits-e1-2b-to-swedish-ai-push/
- The Decoder，Mistral 年化收入一年增长 20 倍：https://the-decoder.com/mistrals-revenue-grows-20x-in-one-year-as-europe-pushes-for-ai-independence/
- Datastudios，Large 4 开放权重的部署硬件与跑分对比：https://www.datastudios.org/post/mistral-large-4-open-weights-1m-context-modified-mit-license
- Sacra，Mistral 收入估算：https://sacra.com/c/mistral/

---

⬅️ 上一篇：[3分钟搞懂xAI（SpaceXSI）](../06-xai/README.md) ｜ [📚 返回目录](../README.md) ｜ 下一篇：[3分钟搞懂Midjourney](../08-midjourney/README.md) ➡️
