# 3分钟搞懂Llama

> ⭐⭐需要一些基础 · 阅读时间 3分钟 · 更新于 2026-11-03
>
> Llama 是 Meta 放出权重、人人可下载的大模型系列，带火了 llama.cpp、Ollama 这条本地部署的路。但 Llama 4 之后 Meta 改走 Muse 系列，Llama 已经不再是 Meta 的主力模型。本文讲清它的来历、许可证限制、现状，以及 2026 年该怎么用。

## 一句话定义

**Llama** = Meta（Facebook 的母公司）从 2023 年开始发布的一系列大模型。和 GPT、Claude 只能通过网页或 API 调用不同，Meta 把 Llama 训练好的**模型权重**直接放出来，任何人都可以下载到自己的电脑或服务器上运行、修改和微调，不需要把数据交给别人。

这里的“权重”可以理解成模型训练完之后得到的那一大堆参数，也就是模型的“大脑”。拿到权重，就等于拿到了一个可以自己运行的模型。

## Llama 放出来的是一份菜谱，不是一家餐厅

GPT、Claude 像高档餐厅：菜做得好，但你只能点单付费，进不了后厨，也改不了菜的口味。

Llama 更像 Meta 把菜谱和食材一起送给了你。你可以拿回家自己做，可以按自己的口味改，也可以拿去开店再加工卖给别人。代价是你得自己准备厨房（显卡、内存这些算力），还得会一点厨艺（部署和调参的技术）。

![闭源模型像餐厅只能点单，Llama 像把菜谱和食材带回家](images/03-comparison-restaurant-vs-recipe.jpg)

落到实际操作上，拿到 Llama 之后一般有三种用法：

- **直接在本机运行**：用 Ollama、LM Studio 这类工具，一条命令就能把模型跑起来，比如 `ollama run llama3.1`，8B 版本量化之后普通笔记本就能跑。
- **微调成专属模型**：用自己的数据在 Llama 基础上继续训练，比如用 **LoRA** 这种只改一小部分参数的方法，让它更懂你的行业术语或者回答风格。
- **部署成自己的服务**：放到公司服务器或者云上，用 vLLM 这类推理框架对外提供接口，数据不出自己的机房。

需要注意的是，官方渠道下载 Llama 并不是点一下就行。在 Hugging Face 上下载 Meta 官方仓库的权重之前，需要先填写信息并同意许可证，审核通过后才能下载。国内也可以从魔搭社区等平台的镜像获取。

## 从泄露到可商用，Llama 一路是怎么走过来的

Llama 的每一代，几乎都对应着开放模型圈子的一个转折点：

| 版本 | 发布时间 | 主要尺寸 | 这一代的意义 |
|---|---|---|---|
| Llama 1 | 2023 年 2 月 | 7B、13B、33B、65B | 只给研究人员申请使用，不能商用。发布约一周后权重就在网上泄露，反而让大家第一次能在自己电脑上跑大模型 |
| Llama 2 | 2023 年 7 月 | 7B、13B、70B | 第一次允许商用，创业公司可以放心拿来做产品，开放模型生态从这时候开始爆发 |
| Llama 3 | 2024 年 4 月 | 8B、70B | 能力明显提升，8B 版本成了很多人入门本地部署的首选 |
| Llama 3.1 | 2024 年 7 月 | 8B、70B、405B | 上下文提到 128K，405B 是当时最大的开放权重模型之一，第一次让开放模型接近顶级闭源模型的水平 |
| Llama 3.2 | 2024 年 9 月 | 1B、3B、11B、90B | 1B、3B 能跑在手机上，11B、90B 开始支持看图 |
| Llama 3.3 | 2024 年 12 月 | 70B | 70B 的成本接近 405B 的效果 |
| Llama 4 | 2025 年 4 月 | Scout、Maverick | 改用混合专家（MoE）架构，原生支持图文输入 |

Llama 4 这一代和之前有比较大的变化，它用的是**混合专家（MoE）**架构：模型里有很多组“专家”参数，每次回答只调用其中一小部分，所以总参数很大，但实际计算量不算大。

![Llama 4 的混合专家结构：路由器从多个专家里挑出一部分参与计算](images/01-llama4-moe-architecture.jpg)
*图注：Meta 在 Llama 4 发布博客里给出的 MoE 结构示意图。每一层里，Router（路由器）会给每个 token 挑选 Routed Experts（路由专家）中的一个来计算，再加上一个所有 token 都会经过的 Shared Expert（共享专家），没被选中的专家这一轮不参与计算。*

- **Llama 4 Scout**：总参数约 109B，每次只激活 17B，上下文长度达到 1000 万 token。Meta 表示它用 4-bit 量化后可以在单张 H100 显卡上运行。
- **Llama 4 Maverick**：总参数约 400B，同样每次激活 17B，上下文长度 100 万 token。
- **Llama 4 Behemoth**：发布时宣布的最大一档，总参数约 2 万亿，但一直没有公开发布。

![Meta 发布 Llama 4 时公布的三款模型参数](images/02-llama4-model-lineup.jpg)
*图注：Meta 发布 Llama 4 时的官方配图。Scout 和 Maverick 下方标的是 Available（可下载），Behemoth 下方标的是 Preview（预览），它被定位成用来蒸馏小模型的“老师模型”，截至写这篇文章时仍然没有公开发布。*

## 本地大模型这条路，是 Llama 带出来的

如果没有 Llama，“在自己电脑上跑大模型”这件事可能会晚很久才能普及到普通用户。

2023 年 3 月，开发者 Georgi Gerganov 为了能在 MacBook 上跑 Llama，写了一个纯 C/C++ 的推理程序，这就是后来的 **llama.cpp**。它配合量化技术，把原本需要专业显卡才能跑的模型，压缩到普通电脑的内存里也能跑起来。之后出现的 **Ollama**，名字也来自 Llama，它把下载模型、配置环境这些步骤包装成了一条命令，让不懂技术的人也能用上本地模型。

今天这些工具早就不只支持 Llama 了，千问、DeepSeek、Gemma 等开源模型都能在上面运行，但这套生态最早其实是围绕 Llama 发展起来的。

本地部署能带来的好处，可以总结为以下几类：

| 你的需求 | 本地部署能做到的 |
|---|---|
| 数据不想上传到云端 | 模型跑在自己的设备上，数据不出本机 |
| 不想按调用次数付费 | 硬件到位之后，调用多少次都不再额外花钱 |
| 需要一个专属模型 | 可以用自己的数据微调，改成自己想要的样子 |
| 网络环境受限 | 断网也能用 |

另一个影响是**衍生模型**。因为 Llama 允许修改和再发布，全世界的开发者在它的基础上微调出了大量的模型，有专门写代码的，有专门做医疗问答的，也有专门做中文对话的。早期国内很多团队做中文大模型，也是先从 Llama 起步的。

![动画：一张 Llama 菜谱卡被复制、贴上不同用途的便签，再一层层分叉成一棵衍生模型树](images/01-recipe-tree.gif)

## 开放权重和开源软件，差在哪里

这是关于 Llama 最容易搞错的一点。Meta 自己一直把 Llama 称为“开源模型”，但更准确的说法是**开放权重**（open weights）。

开源软件的通常标准是：源代码完全公开，任何人都可以出于任何目的使用、修改和再分发，不附加额外的限制。Llama 和这个标准之间有两处差距。

第一，**训练数据没有公开**。你能拿到训练好的权重，但不知道它具体是用哪些数据训练出来的，也没法从头复现一遍。

第二，**许可证有附加条款**。以 Llama 4 的社区许可证为例：

- **超大公司要单独申请**：如果在 Llama 4 发布的时候，你的产品月活用户已经超过 7 亿，就必须向 Meta 单独申请授权。这条基本只会影响到少数几家互联网巨头。
- **要标注“Built with Llama”**：如果你分发 Llama 或者基于它做的产品，需要在网站、界面或者文档里明显地标出“Built with Llama”。
- **衍生模型要以 Llama 开头命名**：用 Llama 或它的输出训练、微调出来的模型，如果要对外发布，名字必须以“Llama”开头。
- **要遵守使用政策**：Meta 另外有一份可接受使用政策，列出了不允许的用途。其中 Llama 3.2 和 Llama 4 的多模态模型，授权不覆盖住在欧盟的个人和总部在欧盟的公司。

正因为这些限制，开源促进会（OSI）明确表示 Llama 的许可证不符合开源的定义，自由软件基金会（FSF）也在 2025 年 1 月把 Llama 3.1 的许可证归为非自由许可证。

对普通开发者和中小公司来说，这些条款大多不影响正常的商用。但如果你要正式拿它做产品，特别是要发布衍生模型，还是要先把许可证读一遍。

![开放权重拿到了什么、没公开什么，以及 Llama 许可证的附加条款](images/04-infographic-open-weights-vs-open-source.jpg)

## Llama 4 之后，Meta 换了路线

Llama 4 发布之后的反响并不好，这也成了 Meta 调整方向的起点。

当时 Meta 宣传 Llama 4 在 LMArena 这个靠用户投票打分的榜单上排名很靠前，但后来大家发现，上榜的是一个专门针对对话偏好调过的“实验版”，并不是开放下载的那个版本。LMArena 也公开表示 Meta 应该把这一点说得更清楚。再加上实际使用中，很多开发者觉得它的编程和推理能力比不上同期的 DeepSeek、千问，Llama 4 的口碑受到了不小的影响，最大的 Behemoth 也一直没有发布。

之后 Meta 做了一系列调整：

- **2025 年 6 月**：Meta 投资数据标注公司 Scale AI，请它的创始人 Alexandr Wang 来担任首席 AI 官，并成立了 **Meta 超级智能实验室**（MSL），把原来的 AI 团队都收归到它的下面。
- **2025 年 11 月**：在 Meta 工作了十多年的首席 AI 科学家杨立昆（Yann LeCun）离职创业。
- **2026 年 4 月**：MSL 发布了第一个新模型 **Muse Spark**，用来驱动 Meta AI 助手。这一次 Meta 没有放出权重，它是一个闭源模型。
- **2026 年 8 月**：Meta 发布了 300 亿参数的 **Muse Glimmer**，开放权重，而且用的是 Apache 2.0 许可证。这是一个标准的开源许可证，没有 Llama 许可证里的那些附加条款，主打在个人电脑上本地运行。
- **2026 年 10 月**：Meta 发布了 **Muse Spark Open**，这是 Muse Spark 的开放权重版本，总参数 816B，每次激活 42B，支持 100 万 token 上下文。它用的是新的 Muse 模型许可证，同样要求标注“Built with Muse Spark Open”，而对外提供模型服务、年收入超过 2000 万美元的公司，需要和 Meta 另签协议。

也就是说，到 2026 年 11 月，Meta 已经没有再发布新的 Llama 模型了，Llama 4 仍然是最新的一代。Meta 也没有宣布停掉 Llama，已经发布的 Llama 模型照样可以下载和使用，但 Meta 新的主力模型，无论闭源还是开放，都已经换成了 Muse 这个名字。

## 2026 年了，还要不要用 Llama

Llama 不再是开放模型里最强的那一个，但这不代表它没用了。可以按你的需求来选：

| 你的情况 | 建议 |
|---|---|
| 刚开始学本地部署、学微调 | Llama 3.1 8B、Llama 3.2 3B 仍然很合适，教程和社区资料是最多的 |
| 已有项目基于 Llama 在跑 | 不用急着迁移，模型不会因为 Meta 换路线就失效 |
| 追求开放模型里的最好效果 | 优先看千问、DeepSeek、GLM、Kimi 这些国产开放模型，以及 Meta 新的 Muse Spark Open |
| 主要处理中文内容 | 国产开放模型通常比 Llama 更合适，Llama 的训练数据以英文为主 |
| 要做商业产品，不想被许可证约束 | 优先选 Apache 2.0、MIT 这类标准开源许可证的模型，比如千问的大部分模型、Muse Glimmer |

还有一点值得知道：在 Hugging Face 上，基于千问做的衍生模型数量已经超过了 Llama。开放模型这个赛道里，主角已经从 Llama 一家，变成了国内外多家模型一起竞争。这对开发者来说是好事，因为可以选的模型越来越多了。

## 几个常见的误解

**误解 1：Llama 免费，所以用它不花钱**

模型本身是免费下载的，但运行它需要显卡、内存和电费。8B 这样的小模型普通电脑就能跑，但 Llama 4 Maverick 这种几百 B 参数的模型，需要多张专业显卡才能跑起来，如果调用量不大，购买硬件的费用不一定比直接调用 API 便宜。

**误解 2：Meta 的模型都是开源的**

Llama 是开放权重，不是严格意义上的开源。而 2026 年 4 月发布的 Muse Spark 根本没有放出权重，是闭源的。现在的 Meta 是开放模型和闭源模型两条线同时在做。

**误解 3：Llama 已经停了，不能用了**

Meta 只是没有再发布新的 Llama，旧版本照样可以下载使用，llama.cpp、Ollama 这些工具也都还在持续支持。只是如果你要选一个新模型来开始项目，Llama 不再是唯一的首选了。

## 时效性提醒

开放模型这个领域变化非常快，下面这些内容最容易过时：

- Meta 后续会不会再发布 Llama 系列的新模型，Muse 系列会不会完全取代 Llama
- 各家开放模型的排名，几乎每隔几个月就会变一次
- Llama 和 Muse 的许可证条款，以官方最新版本为准

**建议**：正式商用之前，先去 Meta 官网和 Hugging Face 模型页面核对最新的许可证。

💬 **互动话题**：你在自己电脑上跑过本地大模型吗？用的是 Llama，还是千问、DeepSeek 这些模型？

📖 **相关阅读**：

- [3分钟搞懂开源大模型](../14-open-source-llm/README.md) - 开放模型的整体格局
- [3分钟搞懂Qwen](../07-qwen/README.md) - 衍生模型数量超过 Llama 的国产开放模型
- [3分钟搞懂Ollama](../../07-dev-tools/11-ollama/README.md) - 一条命令在本机跑大模型
- [3分钟搞懂模型量化](../../04-advanced/11-quantization/README.md) - 大模型为什么能塞进普通电脑
- [3分钟搞懂AI微调和LoRA](../../04-advanced/08-fine-tuning-and-lora/README.md) - 怎么把 Llama 调成专属模型

**资料来源**：

- Meta AI，Introducing Meta Llama 3（2024-04-18）：https://ai.meta.com/blog/meta-llama-3/
- Meta AI，The Llama 4 herd（2025-04-05，文中两张配图均出自这篇博客）：https://ai.meta.com/blog/llama-4-multimodal-intelligence/
- Llama 4 Community License：https://github.com/meta-llama/llama-models/blob/main/models/llama4/LICENSE
- Hugging Face，Llama 4 Maverick 模型页：https://huggingface.co/meta-llama/Llama-4-Maverick-17B-128E
- Wikipedia，Llama (language model)：https://en.wikipedia.org/wiki/Llama_(language_model)
- Wikipedia，Meta Superintelligence Labs：https://en.wikipedia.org/wiki/Meta_Superintelligence_Labs
- TechCrunch，Meta launches an open-weight AI model that runs on Macs（2026-10-15）：https://techcrunch.com/2026/10/15/meta-launches-an-open-weight-model-that-runs-on-macs/
- Unite.AI，Meta's 816B-Parameter Muse Spark Open Weights Are Now Public：https://www.unite.ai/metas-816b-parameter-muse-spark-open-weights-are-now-public/
- LM Studio，Muse Glimmer 发布支持：https://lmstudio.ai/blog/muse-glimmer

---

⬅️ 上一篇：[3分钟搞懂Grok](../04-grok/README.md) ｜ [📚 返回目录](../README.md) ｜ 下一篇：[3分钟搞懂DeepSeek模型](../06-deepseek-models/README.md) ➡️
