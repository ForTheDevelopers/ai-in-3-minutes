# 3分钟搞懂微软AI

> ⭐⭐中级 · 阅读时间 3分钟 · 更新于 2026-11-30
>
> Copilot 装进了 Office、Windows 和 GitHub，付费和常用的人却不多；撑起微软 AI 收入的是 Azure，OpenAI 和 Anthropic 都在上面租算力。本文讲清这三块业务，以及自研 MAI 为何主打便宜。

## 一句话定义

**微软 AI** = 微软在这一轮 AI 浪潮里做的三件事：用 **Copilot** 把 AI 助手装进 Office、Windows、GitHub 这些自家软件；用 **Azure** 云平台把算力和各家模型租给企业和 AI 公司；再由 **Microsoft AI（MAI）** 部门研发自己的模型，降低对外部模型的依赖。

微软是最早押注 OpenAI 的大公司，ChatGPT 火了之后，它也是第一个把最强的模型装进办公软件的公司。不过到了 2026 年，微软 AI 的情况和很多人印象里的不太一样：**Copilot 装进了几乎所有入口，但真正付费、天天在用的人并不多；撑起微软 AI 收入的，主要是把算力租出去的 Azure**，而 OpenAI 和它最大的竞争对手 Anthropic，现在都是 Azure 的大客户。

下面按这几块分别来看。

## 先手是怎么拿到的：押注 OpenAI

2019 年 OpenAI 缺钱训练更大的模型，微软投了 10 亿美元，2023 年初又追加了约 100 亿美元，前后累计投入约 130 亿美元。作为交换，微软拿到了 OpenAI 模型的技术授权，OpenAI 的模型也全部跑在 Azure 上。

这笔投资让微软抢到了先手：2023 年 2 月，它把 GPT-4 装进了必应搜索；同年又推出了 Microsoft 365 Copilot 和 Windows 里的 Copilot，GitHub Copilot 更是早在 2021 年就基于 OpenAI 的模型做出来了。

我们可以把那时候的微软理解成一家**经销商**：货是 OpenAI 造的，微软负责把货摆进自己遍布全球的门店里卖。但经销商做久了，问题也会跟着出现：

- 每卖出一份货，都要给上游付成本，Copilot 用的人越多，付出去的模型成本就越高
- 产品最核心的能力握在别人手里，上游涨价、断供，自己都很被动
- 上游一旦想自己开店，双方就从伙伴变成了对手，而 ChatGPT 本身就在和 Copilot 抢用户

所以微软后来的做法是：**继续卖 OpenAI 的货，同时自己建厂，还把 Anthropic 的货也摆上了货架。**

![微软：卖别人的货，也自己开厂](images/01-framework-microsoft-store.jpg)

## Copilot：装进了每个入口，但付费的人不多

微软的打法从来不是做一个爆款 AI App，而是**把 AI 装进大家本来就在用的软件里**：

| 产品 | AI 能做什么 |
|------|------------|
| Word / Excel / PPT | 写文档、处理表格、做幻灯片 |
| Teams / Outlook | 整理会议纪要、起草邮件 |
| GitHub Copilot | 补全代码、按需求改代码、自动审查代码 |
| Windows / Edge | 系统和浏览器里自带的 AI 助手 |
| Copilot Studio / Agent 365 | 企业自己搭 Agent，并统一管理这些 Agent |

![Copilot：把 AI 装进每一个入口](images/02-infographic-copilot-entries.jpg)

当初大家普遍认为，这套打法的优势在于**渠道**：几亿人本来就在用 Office 和 Windows，AI 功能不用专门下载，直接就出现在他们每天打开的界面里。但从 2026 年的数据来看，预装进去并不等于有人用、有人付费。

**企业版的付费人数在涨，但占比还很低。** 2026 年 7 月，微软宣布 Microsoft 365 Copilot 的付费席位超过了 3000 万，4 月时还是 2000 多万。不过 Microsoft 365 的商业用户大约有 4.5 亿，按这个基数估算，付费的比例只有百分之几。到了 10 月底的财报，微软没有再公布付费席位数，只说 Copilot 的日活跃用户环比增长了近 50%、同比增长了 5 倍多，拥有 5 万个以上 Copilot 席位的客户数同比增长了 8 倍多。

微软也在用打包的方式推销售：Microsoft 365 Copilot 单独加购是每人每月 30 美元；2026 年 5 月上线的 **Microsoft 365 E7** 套餐每人每月 99 美元，把 E5 企业版、Copilot、管理 Agent 用的 Agent 365 和身份安全套件打包在了一起。

**面向个人的 Copilot 基本没有打开局面。** 按 Sensor Tower 的数据，2026 年 2 月 Copilot App 的日活跃用户大约是 600 万，同期 ChatGPT 是 4.4 亿，Gemini 是 8200 万。即使有 Windows 预装，用户也没有因此转向 Copilot。

![2026 年 2 月三款 AI 助手 App 的日活跃用户数对比：ChatGPT 4.4 亿，Gemini 8200 万，Copilot 600 万](images/05-copilot-dau-sensor-tower.jpg)
*图注：根据 Sensor Tower 的数据绘制（CNBC 2026 年 3 月 17 日报道引用）。按这组数字，Copilot App 的日活大约只有 ChatGPT 的 1/70、Gemini 的 1/14。这里统计的是单独的 Copilot App，不包括 Office 里的 Microsoft 365 Copilot。*

微软随后做了两次调整：

- **2026 年 3 月**：把个人版和企业版 Copilot 合并成一个部门，交给前 Snap 高管 Jacob Andreou 负责，直接向 CEO 纳德拉汇报；原来负责个人版 Copilot 的 Mustafa Suleyman 转去专心做模型
- **2026 年 5 月前后**：开始把 Copilot 从效果不好的地方撤下来。Xbox 停止在游戏主机上开发 Copilot，Xbox 手机 App 里的 Copilot 也逐步下线；Windows 11 允许用户和企业管理员卸载单独的 Copilot App，截图工具、照片里的 Copilot 按钮也被去掉了

Andreou 当时在 X 上转发这条消息时写道：“要把 Copilot 从那些没有兑现承诺的地方撤下来。”（这条帖子后来被删除了）这说明微软内部也意识到，把 AI 塞进每个角落这条路走不通，**真正有人用的，是那些和具体工作绑得很紧的场景**，比如在 Excel 里分析表格、在 Teams 里整理会议纪要、在 IDE 里写代码。

GitHub Copilot 就属于这一类。它是最早证明“AI 写代码能赚钱”的产品，但这两年 Cursor、Claude Code、Codex 这些对手追得很紧。2026 年 6 月 1 日起，GitHub Copilot 改成了**按用量计费**：月费还是 Pro 10 美元、Pro+ 39 美元、Business 每人 19 美元、Enterprise 每人 39 美元，但月费里只包含等额的 AI 额度，调用高级模型和跑 Agent 任务会按实际消耗的 token 扣费，用超了就要另外付钱。代码补全仍然包含在月费里，不额外扣费。

## Azure：真正赚钱的是卖算力

和 Copilot 相比，Azure 的数字要好看得多：

| 指标 | 数据 |
|------|------|
| 2026 财年（截至 2026 年 6 月）全年收入 | 3318 亿美元，同比增长 18% |
| Azure 年收入 | 2026 财年首次超过 1000 亿美元 |
| 2027 财年第一季度（2026 年 7–9 月）Azure 收入 | 332 亿美元，同比增长 48% |
| 商业合同里还没确认的收入 | 6770 亿美元，同比增长 73% |
| 同一季度的资本支出 | 452 亿美元，2026 自然年预计约 1700 亿美元 |

Azure 增长这么快，一个重要原因是**做模型的 AI 公司都在它上面租算力**：OpenAI 在 2025 年的重组中承诺采购约 2500 亿美元的 Azure 算力，Anthropic 也承诺采购 300 亿美元。那 6770 亿美元还没确认的合同收入里，有相当一部分就来自这类长期算力合同，不过微软没有公布其中各家具体占多少。

企业客户则通过 **Microsoft Foundry**（原来的 Azure AI Foundry）调用模型，这里同时提供 OpenAI、Anthropic、微软自研的 MAI 以及各种开源模型。微软在 10 月的财报里说，Foundry 的客户已经超过 12 万家，收入同比增长了 2 倍多。

为了降低算力成本，微软也在做自己的芯片。2026 年 1 月发布的 **Maia 200** 是一款专门用来跑推理的芯片，已经部署在美国的部分数据中心，用来补充英伟达和 AMD 的 GPU，而不是完全替代它们。

所以从赚钱的角度看，微软 AI 更像一个**房东**：谁的模型更强不要紧，只要大家都在它的云上训练和运行模型，它都能收租。代价是每个季度四五百亿美元的资本支出，这些数据中心能不能持续租出去，要看 AI 需求能不能一直保持现在的增长速度。

## 和 OpenAI：从独家绑定变成“最大股东之一”

微软和 OpenAI 的关系，在 2025 到 2026 年间改了两次：

- **2025 年 10 月**：OpenAI 完成重组，变成由非营利基金会控股的公益公司，微软持有约 27% 的股份
- **2026 年 4 月 27 日**：双方再次修改协议，主要有这几条变化
  - **不再独家**：OpenAI 可以通过任何一家云平台卖自己的产品，但 Azure 仍然是首选，新产品原则上先在 Azure 上线
  - **授权到 2032 年**：微软可以使用 OpenAI 的模型和技术到 2032 年，但不再是独家授权；原合同里“一旦 OpenAI 宣布做出 AGI，微软的部分权利就会终止”的条款也被删掉了
  - **分成调整**：微软不再从 Azure OpenAI 的收入里给 OpenAI 分成；OpenAI 给微软的分成继续到 2030 年，比例不变，但设了总额上限，而且不再和 OpenAI 的技术进展挂钩

![微软与 OpenAI 关系变化](images/04-comparison-openai-relationship.jpg)

对微软来说，这次修改换来的是确定性：不用再担心哪天 OpenAI 宣布做出了 AGI，自己的授权就被收回。而 OpenAI 拿到的是选择其他云平台和销售渠道的自由。

不过双方的竞争也越来越明显。ChatGPT 和 Copilot 在抢同一批办公用户，OpenAI 推出的 Codex 也在和 GitHub Copilot 抢开发者。2026 年 11 月有媒体报道，Suleyman 已经让团队为“万一 OpenAI 收回技术授权”这种情况做准备，双方则回应说合作条款没有任何变化。

## 和 Anthropic：投资方、房东，也是竞争对手

在调整和 OpenAI 关系的同时，微软和 Anthropic 走得越来越近：

| 时间 | 发生了什么 |
|------|-----------|
| 2025 年 9 月 | Microsoft 365 Copilot 开始可以选用 Claude 模型 |
| 2025 年 11 月 | 微软宣布向 Anthropic 投资最多 50 亿美元，Anthropic 承诺采购 300 亿美元的 Azure 算力 |
| 2026 年 3 月 | 推出和 Anthropic 合作开发的 **Copilot Cowork**，把 Claude Cowork 的能力带进 Microsoft 365，可以替你做 PPT、把数据整理进 Excel、发邮件约同事开会 |
| 2026 年 11 月 | Anthropic 在纳斯达克上市，微软在上市时又认购了约 10 亿美元的无投票权股票 |

现在 GitHub Copilot 和 Microsoft 365 Copilot 里都能选用 Claude，Foundry 上也能直接调用 Claude。这样一来，微软同时是 Anthropic 的投资方、算力供应商和渠道；而 Claude 本身也在通过 Claude Code、Claude Cowork 直接争夺企业用户，在编程和办公上和微软自己的产品存在竞争。

**这种“既合作又竞争”的关系，正是微软现在的常态**：OpenAI 和 Anthropic 是它最重要的模型供应商、最大的云客户，同时也是它在应用层的对手。

## MAI：自研模型走“便宜够用”的路线

微软自研模型这件事，是一步步推进的：

| 时间 | 发生了什么 |
|------|-----------|
| 2024 年 3 月 | 成立 Microsoft AI（MAI）部门，由 DeepMind 联合创始人 Mustafa Suleyman 负责 |
| 2025 年 8 月 | 发布第一批自研模型 MAI-Voice-1（语音生成）和 MAI-1-preview（文字） |
| 2025 年 10 月 | 发布图片生成模型 MAI-Image-1 |
| 2025 年 11 月 | 成立 MAI 超级智能团队，专门研发前沿模型 |
| 2026 年 4 月 | 在 Foundry 上线 MAI-Transcribe-1（语音转文字）、MAI-Voice-1、MAI-Image-2 三款模型 |
| 2026 年 6 月 | Build 大会发布 7 款模型，包括首个推理模型 **MAI-Thinking-1**、编程模型 MAI-Code-1、图片模型 MAI-Image-2.5 |
| 2026 年 11 月 | Ignite 大会发布编程模型 **MAI Code 2** 和 MAI Code 2 Flash、安全模型 MAI Cyber 2 Flash、图片编辑模型 MAI Image 2.7 等 |

![微软自研模型 MAI 路线图（2024–2026 年 6 月）](images/03-timeline-mai-roadmap.jpg)

从这些模型能看出微软的思路：**不急着做一个和 GPT、Claude 正面比拼的通用大模型，而是先在编程、语音、图片、安全这些具体场景里，做出够用又便宜得多的模型。** Suleyman 自己的说法是，未来三到五年要做的是“为降低成本而优化”的企业级模型。

以 11 月发布的 MAI Code 2 为例，微软公布的成绩是：在它选的四项编程测试里，平均能达到 OpenAI GPT-6.1 Sol 的 98%，价格只有对方的 40%。需要注意的是，这是微软自己测的结果，价格也是按 50% 的推广价算的，推广价到 2027 年 5 月结束，之后输入价格从每百万 token 0.5 美元涨到 1 美元，输出从 2.5 美元涨到 5 美元。MAI Code 2 和 Flash 版已经可以在 GitHub Copilot 里选用。

![微软公布的 MAI Code 2 跑分图：平均通过率 MAI Code 2 为 63.2%，GPT-6.1 Sol 为 64.1%，Claude Opus 5.5 为 65.3%；平均每个任务的成本分别是 0.309、0.761 和 6.306 美元](images/06-mai-code-2-benchmark.jpg)
*图注：微软在 MAI Code 2 发布博客里给出的对比图。左边是四项编程测试（DeepSWE 1.1、Terminal-Bench 2.1、SWE Atlas、FrontierCode v1.1）的平均通过率，右边是平均每个任务花掉的钱，三个模型都开到了最高推理强度。可以看到三者的通过率只差一两个百分点，但 Claude Opus 5.5 每个任务的成本是 MAI Code 2 的 20 倍左右。MAI Code 2 的成本按 50% 推广价计算，按原价算会翻倍。博客里的分项数据也显示，在 SWE Atlas 上 MAI Code 2 是 43.1%，明显低于 Claude Opus 5.5 的 57.5%。*

这些模型已经实际用进了微软的产品里：MAI-Image-2.5 负责 PowerPoint 里的图片生成，MAI Code 系列可以在 GitHub Copilot 和 VS Code 里选用。微软还推出了 **MAI Licensed Weights**，让符合条件的企业拿到 MAI 模型的权重，用自己的数据微调后，部署在自己的 Azure 环境里。

做自研模型最主要的原因是**成本**。Copilot 每天的调用量非常大，很多办公、写代码的场景其实用不上最贵的模型，换成一个够用又便宜的自研模型，省下来的模型费用就是实实在在的利润。另一个原因是**自主权**：核心能力握在自己手里，和 OpenAI 谈判时也更有底气。

不过，微软最强的通用模型还没有拿出来。6 月发布的 MAI-Thinking-1 在 SWE-Bench Pro 编程测试上和 Claude Opus 4.6 打平（同样是微软自己公布的成绩），但目前只在 Foundry 上小范围预览。Suleyman 表示，前沿模型的预训练已经做出了很好的结果，但没有给出发布时间。**在这之前，Copilot 里最难的任务，还是要靠 OpenAI 和 Anthropic 的模型来完成。**

## 微软 AI 常被误会的地方

**Copilot 不是 ChatGPT 换了个名字。** ChatGPT 是一个独立的对话产品，而 Copilot 是嵌在具体软件里的功能：在 Excel 里它能读到你的表格，在 Teams 里它能读到会议记录，在 GitHub 里它能理解你的代码库，拿到的上下文完全不同。而且 Copilot 背后也不只用 OpenAI 的模型，Claude 和 MAI 都在里面。

**微软和 OpenAI 也没有闹掰。** 独家绑定结束了，但微软仍然是 OpenAI 的大股东，可以用它的技术到 2032 年，OpenAI 也还是 Azure 最大的客户之一。双方都需要对方：OpenAI 需要算力，微软需要顶级模型作为高端选项。

**“渠道为王”也只说对了一半。** 微软握着 Office、Windows 这些入口，但个人版 Copilot 的使用量远远比不上 ChatGPT，企业版的付费比例也不高。入口能让用户看到 AI 功能，但要让用户愿意付费、每天去用，还是要靠功能本身真的能帮上忙。

## 国内能用吗？

面向个人的 Copilot 和 Microsoft 365 Copilot 目前都**没有在中国内地正式提供**。比较特殊的是 GitHub Copilot，国内开发者一般可以直接订阅使用，不过具体能用哪些模型、怎么付费，还是要以 GitHub 官方的说明为准。

如果你在国内，想找功能类似的产品，可以看看这些：

- **AI 办公**：WPS AI，以及钉钉、飞书、企业微信里自带的 AI 助手
- **AI 编程**：TRAE、通义灵码、腾讯云 CodeBuddy、文心快码等
- **企业接入模型**：阿里云百炼、火山引擎、腾讯云、百度智能云千帆等国内云平台

## 时效性提醒

下面这些内容变化很快：

- **Copilot 的产品和价格**：微软还在调整 Copilot 放在哪些地方、怎么打包收费，GitHub Copilot 的计费方式在 2026 年刚改过一次
- **MAI 模型**：几个月就会发布一批新模型，MAI-Thinking-1 仍在预览，通用的前沿模型还没有发布时间
- **和 OpenAI、Anthropic 的关系**：协议细节来自公司公告和媒体报道，以官方说明为准
- **财务数据**：微软每个季度更新一次财报，下一次是 2027 财年第二季度（2026 年 10–12 月）

**建议**：访问官网查看最新信息

- Microsoft AI：https://microsoft.ai
- Microsoft 365 Copilot：https://www.microsoft.com/microsoft-365/copilot
- GitHub Copilot：https://github.com/features/copilot
- 微软投资者关系：https://www.microsoft.com/investor

💬 **互动话题**：你的公司给你开通 Microsoft 365 Copilot 了吗？它真的帮你省下了时间，还是只是界面上多了一个按钮？

📖 **相关阅读**：

- [3分钟搞懂OpenAI](../01-openai/README.md) - 微软投资最多的 AI 公司，也是 Azure 最大的客户之一
- [3分钟搞懂Anthropic](../02-anthropic/README.md) - 微软的新伙伴，Copilot 里的 Claude 来自这里
- [3分钟搞懂Google-AI](../03-google-ai/README.md) - 同样握着办公和系统入口，但用的是自研模型和芯片
- [3分钟搞懂英伟达](../09-nvidia/README.md) - 微软数据中心里大部分 GPU 的供应商
- [3分钟搞懂AI代码助手](../../07-dev-tools/02-ai-code-assistant/README.md) - GitHub Copilot 和同类工具怎么选
- [3分钟搞懂AI办公助手](../../06-applications/02-ai-office-assistant/README.md) - Copilot 和国内 AI 办公产品
- [3分钟搞懂AI商业模式](../../08-business-ethics/01-ai-business-models/README.md) - 卖算力、卖订阅、按用量收费各有什么不同

**资料来源**：

- 微软，2027 财年第一季度财报（2026-10-28）：https://www.microsoft.com/en-us/investor/earnings/fy-2027-q1/press-release-webcast
- 微软，2027 财年第一季度财报电话会：https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1
- 微软，Microsoft Cloud and AI strength fuels fourth quarter results（2026-07-29）：https://news.microsoft.com/source/2026/07/29/microsoft-cloud-and-ai-strength-fuels-fourth-quarter-results-4
- Data Studios，Microsoft Q1 FY27 results（资本支出和合同收入）：https://www.datastudios.org/post/microsoft-q1-fy27-results-azure-48-percent-33-2-billion-capex-45-2-billion
- 微软官方博客，The next phase of the Microsoft-OpenAI partnership（2026-04-27）：https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/
- OpenAI，Built to benefit everyone（2025-10-28，重组和股权结构）：https://openai.com/index/built-to-benefit-everyone/
- CNBC，Microsoft shakes up Copilot AI leadership team, freeing up Suleyman to build new models（2026-03-17）：https://www.cnbc.com/2026/03/17/microsoft-copilot-ai-suleyman.html
- Windows Latest，Windows 11 pulls back AI as Microsoft plans to remove Copilot where it doesn't meet its promise（2026-05-07）：https://www.windowslatest.com/2026/05/07/windows-11-pulls-back-ai-as-microsoft-plans-to-remove-copilot-where-it-doesnt-meet-its-promise/
- Windows Latest，Microsoft 365 Copilot adoption is under 4.5% after 3 years（2026-07-07）：https://www.windowslatest.com/2026/07/07/microsoft-365-copilot-adoption-is-under-4-5-after-3-years/
- The Next Web，Microsoft is finally making Copilot optional（2026-05-25）：https://thenextweb.com/news/only-3-3-per-cent-of-users-pay-for-copilot-so-microsoft-is-finally-making-it-optional
- Windows Central，New Microsoft 365 E7 subscription bundles Copilot and Agent 365：https://www.windowscentral.com/artificial-intelligence/microsoft-copilot/new-microsoft-365-e7-subscription-bundles-copilot-and-agent-365
- Yahoo Finance，Microsoft and Anthropic team up to bring Claude Cowork to Microsoft 365（2026-03-09）：https://finance.yahoo.com/news/microsoft-and-anthropic-team-up-to-bring-claude-cowork-to-microsoft-365-130001836.html
- GitHub Blog，GitHub Copilot is moving to usage-based billing（2026-04-27）：https://github.blog/news-insights/company-news/github-copilot-is-moving-to-usage-based-billing/
- 微软官方博客，Maia 200: The AI accelerator built for inference（2026-01-26）：https://blogs.microsoft.com/blog/2026/01/26/maia-200/
- Thurrott，Build 2026: Microsoft launches first flagship reasoning AI model and more（2026-06-02）：https://www.thurrott.com/a-i/336960/build-2026-microsoft-launches-first-flagship-reasoning-ai-model-and-more
- TechCrunch，Microsoft takes on AI rivals with three new foundational models（2026-04-02）：https://techcrunch.com/2026/04/02/microsoft-takes-on-ai-rivals-with-three-new-foundational-models/
- The Next Web，Microsoft says MAI Code 2 matches 98% of GPT-6.1 Sol at 40% of the price（2026-11-19）：https://thenextweb.com/news/microsoft-mai-code-2-licensed-weights-ignite
- Axios，Microsoft aims to challenge OpenAI, Anthropic with cheaper, specialized AI models（2026-11-17）：https://www.axios.com/2026/11/17/microsoft-ai-models-openai-anthropic-ignite
- Dataconomy，Microsoft prepares for possible loss of OpenAI technology access（2026-11-23，转述 The Information 报道）：https://dataconomy.com/2026/11/23/microsoft-prepares-for-possible-loss-of-openai-technology/
- TIKR，Microsoft bought into Anthropic（Anthropic 上市时微软认购情况）：https://www.tikr.com/blog/microsoft-bought-into-anthropic-around-350-billion-the-ipo-says-almost-exactly-1-5-trillion
- Wikipedia，Microsoft AI：https://en.wikipedia.org/wiki/Microsoft_AI
- Microsoft AI，Introducing MAI Code 2 and MAI Code 2 Flash（2026-11-17，文中跑分图出处）：https://microsoft.ai/news/introducing-mai-code-2-and-mai-code-2-flash/
- CNBC 引用的 Sensor Tower 数据（文中日活对比图的数据来源）：https://www.cnbc.com/2026/03/17/microsoft-copilot-ai-suleyman.html

---

⬅️ 上一篇：[3分钟搞懂Meta AI](../04-meta-ai/README.md) ｜ [📚 返回目录](../README.md) ｜ 下一篇：[3分钟搞懂xAI（SpaceXSI）](../06-xai/README.md) ➡️
