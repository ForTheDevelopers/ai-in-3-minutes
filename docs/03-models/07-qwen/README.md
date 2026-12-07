# 3分钟搞懂Qwen

> ⭐⭐需要一些基础 · 阅读时间 3分钟 · 更新于 2026-11-04
>
> Qwen 是阿里的大模型系列，也是衍生模型最多的开源底座之一。但截至 Qwen3.8，最强的版本已经改用限制商用的许可证，只有中小尺寸仍是 Apache 2.0。本文讲清它的名字、版本号、三种许可证和上手方式。

## 一句话定义

**Qwen**（中文名千问，早期叫通义千问）是阿里巴巴做的一系列大模型，能聊天、写代码、看图、听语音，也能当 Agent 去操作电脑和手机。它最大的特点是开放：阿里把几十个不同尺寸的模型权重放到网上，任何人都能下载、部署、改造，其中不少可以免费商用。

你在千问 App 里聊天、在阿里云百炼上调用 `qwen3.8-flash` 这样的 API，或者用 Ollama、LM Studio 在自己电脑上跑一个 Qwen 小模型，用的都是这一套模型。

## 千问、通义、Qwen，是不是一回事？

是同一个东西，只是名字换过几次，很容易被搞混。

2023 年 4 月阿里推出它的时候，中文名叫“**通义千问**”，英文名叫 **Qwen**。后来阿里把“通义”当成大模型业务的总品牌，模型本身统一叫 Qwen。2025 年 11 月，原来的“通义 App”改名为“**千问 App**”，版本号直接从 3.x 跳到 5.0，阿里也开始大力推这个 App。据 IT 之家报道，阿里宣布千问 App 公测 23 天月活就突破了 3000 万。

所以现在可以这样对应：

| 你看到的名字 | 指的是什么 |
|---|---|
| Qwen、千问 | 模型系列本身 |
| 千问 App | 面向普通用户的聊天 App，以前叫通义 App |
| 阿里云百炼、QwenCloud | 开发者调用 Qwen API 的平台，前者是国内站，后者是国际站 |
| Hugging Face、魔搭社区上的 Qwen | 开放下载的模型权重 |

## 版本号怎么看？

Qwen 发版非常快，2026 年光大版本就发了 3.5、3.6、3.7、3.8 四代。看懂命名规则，选模型的时候会省事很多。

**数字是代际**。Qwen 走过的主要版本如下：

| 时间 | 版本 | 这一代的变化 |
|---|---|---|
| 2023 年 8 月 | Qwen-7B | 第一次开放权重 |
| 2024 年 6 月、9 月 | Qwen2、Qwen2.5 | 小尺寸改用 Apache 2.0，开始在开源榜单上和 Llama 正面竞争 |
| 2025 年 4 月 | Qwen3 | 同一个模型可以切换“思考”和“不思考”，覆盖 0.6B 到 235B |
| 2025 年 9 月 | Qwen3-Max、Qwen3-Next | Max 参数超过 1 万亿但不开放；Next 试验了新的混合注意力架构 |
| 2026 年 2–3 月 | Qwen3.5 | 文本和图像从训练一开始就放在一起学，支持 201 种语言和方言 |
| 2026 年 4–6 月 | Qwen3.6、Qwen3.7 | 重点加强编程和 Agent，3.7 的 Max、Plus 只提供 API |
| 2026 年 8 月 | Qwen3.8 | Max 级别第一次开放权重，上下文默认 100 万 token |

**后缀是档位**。只提供 API 的版本按 Max、Plus、Flash 分档：**Max** 最强也最贵，**Flash** 速度快、价格低，日常用得最多，**Plus** 在两者中间。截至 2026 年 11 月，最新的是 `qwen3.8-max` 和 `qwen3.8-flash`。

**开放权重的版本直接写参数量**。比如 `Qwen3.8-27B` 是一个 270 亿参数的模型，每次计算所有参数都参与，这种叫稠密模型。`Qwen3.8-2.4T-A95B` 里的 2.4T 是总参数 2.4 万亿，A95B 表示每个 token 只激活其中 950 亿，这是**混合专家（MoE）**模型：模型里有很多“专家”子网络，每次只挑几个参与计算。总参数大，能装下更多知识；激活的少，算起来就便宜。

**还有一些功能后缀**：带 **VL** 的能看图，**Omni** 能同时处理文字、图片、语音和视频，**Coder** 专门写代码，**Image** 是生图模型。从 3.5 开始，主力模型本身就能看图，所以单独的 VL 版本变少了。

![Qwen 模型名的拆法：第几代、总参数、每次激活的参数、档位和功能后缀](images/03-framework-model-name.jpg)

## 为什么说它是开源模型的“底座”？

很多人知道 Qwen，不是因为用过千问 App，而是因为自己用的某个模型“底子是 Qwen”。

据量子位对 2026 年 9 月云栖大会的报道，阿里已经开源了 460 多个千问模型，整体下载量超过 30 亿次，基于 Qwen 改出来的衍生模型超过 30 万个。衍生模型是别人拿 Qwen 的权重继续训练、微调后再发布的版本，这个数量说明有大量团队把 Qwen 当成起点，而不是从零训练自己的模型。

几个你可能见过的例子：

- 2025 年 DeepSeek-R1 爆火时，大家在 Ollama 里跑的 `deepseek-r1:7b`、`14b`、`32b`，底子就是 Qwen，是用 R1 生成的推理数据训练 Qwen 小模型得到的。
- 新加坡国家 AI 项目 AI Singapore 在 2025 年 11 月宣布，把东南亚语言模型 Sea-Lion 的底座从 Llama 换成 Qwen。
- 很多国内企业做私有化部署时，选的也是 Qwen 的开放版本，因为它中文好、尺寸全，出了问题也容易找到教程和社区经验。

**尺寸齐全**是它能当底座的主要原因。以 Qwen3.5 为例，同一代就放出了 0.8B、2B、4B、9B、27B、35B-A3B、122B-A10B、397B-A17B 一整排，从手机、笔记本到多卡服务器都有对应的选择。别人想做一个跑在手机上的小模型，或者一个企业内部用的大模型，都能在同一个家族里挑到合适的起点，这一点在开源模型里很少见。

![Hugging Face 上的 Qwen3.5 合集，从 397B-A17B 一直排到 0.8B](images/01-qwen35-collection-sizes.jpg)
*图注：Hugging Face 上 Qwen 官方的 Qwen3.5 合集页面。每一行是一个可以下载的模型，从最上面的 397B-A17B 一直排到最下面的 0.8B。名字带 FP8 的是压缩过精度、更省显存的版本，带 Base 的是没有经过对话训练的基础模型，适合拿去继续训练。每行里的“403B”“36B”是参数量，下载箭头后面的数字是下载次数，统计截至写这篇时。*

## 同样是“开源”，许可证分三种

这是 Qwen 最容易被忽略、但对开发者影响最大的变化。早期提到 Qwen，大家默认它是 Apache 2.0，可以随便商用。到了 Qwen3.8，情况已经不一样了。

| 许可证 | 代表模型 | 能不能商用 |
|---|---|---|
| **Apache 2.0** | Qwen3.8-27B、Qwen3.6 系列、Qwen3.5 系列 | 可以，基本没有附加条件 |
| **Qwen Community License 1.0** | Qwen3.8-Flash-Next（总参数 1250 亿） | 大部分用途可以，但部分业务类型需要另签合同，商用前要读条款 |
| **Qwen3.8-Max 许可证** | Qwen3.8-2.4T-A95B | 中小公司可以；做模型 API 服务或 AI 办公助手的公司，如果连续 12 个月收入超过 5000 万美元，要先向阿里申请单独授权 |

![动画：同一道闸口，Apache、社区许可和 Max 许可的权重箱有三种通行规则](images/01-license-gate.gif)

还有一类模型**根本不开放权重**，只能通过 API 用，比如 Qwen3.7-Max、Qwen3.7-Plus 和 Qwen3.8-Omni-Flash。即使是开放了权重的 Qwen3.8-2.4T-A95B，和 API 上的 `qwen3.8-max` 也不完全一样：开放版只能处理文字，而且必须开着思考模式，看图能力只留在 API 版里。

从上面可以看出阿里的思路：中小尺寸继续用最宽松的许可证，扩大生态；最强的版本要么只卖 API，要么开放权重但向大公司收费。这也说明国产大模型正在从“免费换影响力”开始转向了“要收入”。2026 年 3 月，千问团队负责人林俊旸离职时，外界就担心阿里会收缩开源，阿里当时回应会继续坚持开源。从 3.8 的实际情况看，开源确实还在，只是条件多了。

所以如果你要在公司产品里用 Qwen，**先看你下载的那个具体模型的许可证**，不要因为“Qwen 是开源的”就默认可以随便用。

## 想用 Qwen，从哪里开始？

**普通用户直接用千问 App 或网页版**。免费，能聊天、写东西、看图、搜索，从 2026 年 1 月起还陆续接入了点外卖等阿里自家的服务。

**开发者用 API**。国内在阿里云百炼开通，海外用 QwenCloud。另外，`qwen3.8-flash` 模型已经同时兼容 OpenAI 和 Anthropic 两种接口格式，上下文 100 万 token，能输入文字、图片和视频。原来用 OpenAI SDK 写的代码，改一下地址、密钥和模型名就能切过来：

```python
from openai import OpenAI

client = OpenAI(
    api_key="你的百炼 API Key",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)

resp = client.chat.completions.create(
    model="qwen3.8-flash",
    messages=[{"role": "user", "content": "用一句话解释什么是 MoE"}],
)
print(resp.choices[0].message.content)
```

因为兼容 Anthropic 的格式，它也可以接进 Claude Code 这类编程工具当后端模型。阿里自己也有命令行编程工具 Qwen Code。

价格方面，百炼文档里 `qwen3.8-flash` 在北京地域的价格是每百万 token 输入 0.8 元、输出 2.7 元，缓存命中的输入只要 0.1 元。`qwen3.8-max` 要贵得多，用之前建议先在控制台看一下当前价格。要注意的是，思考模式下模型想的过程也按输出计费，开最高力度时实际花费会比你估算的多。

**自己部署开放权重**。权重放在 Hugging Face 和魔搭社区。官方仓库列出的本地方案有 llama.cpp、苹果芯片上的 MLX 和 Transformers，服务器上一般用 vLLM、SGLang。对个人来说比较实际的是 **Qwen3.8-27B**：Apache 2.0 协议，能看图，阿里说量化后笔记本也能跑。如果显存更小，可以选 Qwen3.6-35B-A3B 这类每次只激活 30 亿参数的 MoE 模型，跑起来更轻。至于 2.4 万亿参数的开放版 Max，只有多卡专业服务器才跑得动，主要是给企业和云厂商准备的。

![按设备选 Qwen 的尺寸：手机、笔记本、多卡服务器各自适合的模型](images/04-infographic-device-sizes.jpg)

## 用的时候要注意什么

**跑分以官方说法为主**。在 Qwen 自己公布的对比里，Qwen3.8 开放版在指令遵循、长文档理解上排在前面，但在 SWE-bench Pro 这类真实编程任务上的得分是 67.7 分，Fable 5 是 80.0 分，和最顶级的闭源模型还是会有些差距。这些都是阿里自己整理的数据，实际效果要拿你的任务测一下才知道。

![Qwen3.8 模型卡里的官方跑分对比表](images/02-qwen38-benchmark-table.jpg)
*图注：Qwen3.8-2.4T-A95B 模型卡里的跑分表，最右边高亮的一列就是 Qwen3.8（表里标的是 Qwen3.8-Max），左边依次是 Claude Opus 4.8、Fable 5、GPT-5.6 Sol 和上一代 Qwen3.7-Max。分成三组：Coding Agent 是编程类任务，General Agent 是让模型自己用工具完成多步骤工作，General Capabilities 是知识、指令遵循和长文本这类通用能力。可以看到它在 IFBench（指令遵循）、PaperBench 上是全表最高，但在 SWE-bench Pro、HLE 这些项目上低于 Fable 5。表里的数据由阿里整理，可以当作参考。*

**同一个模型名，背后可能已经换了模型**。百炼上的 `qwen3.8-max` 在 9 月 2 日就升级到了 `qwen3.8-max-0902` 快照。如果你在做产品，对输出稳定性要求高，最好在代码里写带日期的快照名，而不是直接用会自动更新的名字。

**数据和内容合规**。用 App 和 API，数据会传到阿里云的服务器上，公司的敏感数据要先确认规定。和其他国产模型一样，它在部分话题上会拒绝回答。对数据要求严格的场景，可以考虑自己部署开放版本。

**它也会胡说**。看起来推理得很严谨，也照样会编造不存在的函数、论文和数据，重要的结论要自己核对。

## 时效性提醒

- **Qwen4 还没发布**。2026 年 9 月云栖大会上阿里说 Qwen4 正在用新架构训练，10 月底有报道称阿里在活动现场预告了 Qwen4-Max、Plus、Flash 和 27B 四个型号，但截至 11 月 4 日官方还没有正式发布。8 月开放的 Qwen3.8-Flash-Next 被阿里称为 Qwen4 架构的预览版。
- **许可证可能继续变**：从 3.8 开始已经出现三种许可证，下一代用哪种要看发布时的条款。
- **价格和模型名**：百炼调价、旧快照下线都很常见，接 API 之前先看一眼官方的模型发布记录和价格页。

💬 **互动话题**：如果你在公司项目里用过 Qwen 的开放版本，当时有没有仔细看过它的许可证？3.8 的新条款会影响你的选择吗？

📖 **相关阅读**：

- [3分钟搞懂开源大模型](../14-open-source-llm/README.md) - 开源模型的整体格局
- [3分钟搞懂Llama](../05-llama/README.md) - 曾经的开源底座，和 Qwen 对照着看
- [3分钟搞懂DeepSeek模型](../06-deepseek-models/README.md) - 另一个国产开放权重模型
- [3分钟搞懂蒸馏](../../04-advanced/10-distillation/README.md) - R1 小模型是怎么从 Qwen 训练出来的
- [3分钟搞懂推理模型](../../04-advanced/01-reasoning-models/README.md) - 思考模式是怎么回事
- [3分钟搞懂Token和上下文](../../01-basics/06-token-and-context/README.md) - API 按什么计费
- [3分钟搞懂中国AI公司版图](../../05-ecosystem/10-china-ai-landscape/README.md) - 阿里在国内 AI 生态中的位置

**资料来源**：

- GitHub，QwenLM/Qwen3.8（模型列表、发布时间、部署方案）：https://github.com/QwenLM/Qwen3.8
- Hugging Face，Qwen3.8-2.4T-A95B 模型卡（架构、思考模式、官方跑分，图 2 出处）：https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B
- Hugging Face，Qwen3.5 合集（图 1 出处）：https://huggingface.co/collections/Qwen/qwen35
- QwenCloud，模型发布记录：https://docs.qwencloud.com/changelog/models
- 阿里云百炼，qwen3.8-flash 模型文档（上下文、接口兼容、价格）：https://help.aliyun.com/en/model-studio/qwen3-8-flash
- 量子位，2026 云栖大会报道（开源数量、下载量、衍生模型、Qwen4 训练中）：https://www.qbitai.com/2026/09/493625.html
- eWeek，Alibaba Releases Qwen3.8-27B Under Apache 2.0 as Max Model Adds Licensing Limits：https://www.eweek.com/news/alibaba-qwen3-8-27b-license-apac-china/
- Wikipedia，Qwen 词条（版本时间线、许可证、AI Singapore、林俊旸离职）：https://en.wikipedia.org/wiki/Qwen
- 新浪财经，通义 App 更名千问报道（2025-11-17）：https://finance.sina.cn/2025-11-17/detail-infxtkpv5363993.d.html
- IT之家，千问公测 23 天月活破 3000 万相关报道：https://www.ithome.com/0/913/084.htm

---

⬅️ 上一篇：[3分钟搞懂DeepSeek模型](../06-deepseek-models/README.md) ｜ [📚 返回目录](../README.md) ｜ 下一篇：[3分钟搞懂豆包大模型](../08-doubao/README.md) ➡️
