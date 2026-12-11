# 3分钟搞懂Langfuse

> ⭐⭐中级 · 更新于 2026-12-08
>
> AI 应用答错了，接口却照样返回 200。本文用一次答错的客服请求，讲清 Langfuse 怎么记录每一步、怎么接入、怎么把错误变成测试题，以及云端版、自己部署和 LangSmith 怎么选。

## 一句话定义

**Langfuse** = 一个开源的 AI 应用开发平台，它把应用处理每次请求时的检索、模型调用、工具调用都记录下来，连同耗时、花费和评分放在一起，让你能查出 AI 为什么答错，并且验证改完之后有没有变好。

它既有官方托管的云端版，也可以部署在自己的服务器上。2026 年 1 月，Langfuse 团队加入了数据库公司 ClickHouse，并表示会继续开源，也会继续支持自己部署。

## 接口返回 200，不代表 AI 答对了

假设你做了一个电商客服机器人。用户问：“耳机拆封了还能退吗？”机器人回答：“可以，30 天内都能退。”但是店里的新规定是，拆封的耳机只有存在质量问题才能退。

用户来投诉之后，你打开服务器日志，看到的是这样一行：

```
POST /chat  200  2.9s
```

请求成功了，没有报错，速度也正常。普通的监控能告诉你服务有没有挂、接口慢不慢，但它判断不了回答的内容对不对，也不会告诉你模型当时看到了什么资料。

这个错误至少有三种可能：检索时拿到了错误的资料；资料是对的，但模型没有按资料回答；或者提示词里根本没有要求它按资料回答。这三种情况的改法完全不同，如果没有中间过程的记录，你就只能靠猜。

## 一次请求会被记录成一棵树

接入 Langfuse 之后，同样是这次请求，你看到的内容大概是这样的（数字仅为示意）：

```
trace: 一次客服问答                    2.9s
└─ answer                              2.9s
   ├─ search_docs   [retriever]        0.4s
   │    输入: 耳机拆封了还能退吗?
   │    输出: 《退换货规则(旧版)》30 天内可退...
   └─ 模型调用      [generation]       2.5s
        输入: 系统提示词 + 旧版规则 + 用户问题
        输出: 可以, 30 天内都能退。
        用量: 输入 1200 token, 输出 40 token
```

从上往下看，原因就很清楚了：模型是按照资料来回答的，**错在检索这一步拿到了旧版规则**。这时候你去换一个更贵的模型，并不能解决问题，真正要做的是把旧文档从知识库里清理掉。

在 Langfuse 的真实界面里，这棵树是下面这个样子：

![Langfuse 里一次客服问答的记录](images/01-support-trace-tree.jpg)
*图注：Langfuse 官方演示里的一次客服问答，用户问的是怎么修改账号邮箱。左边是步骤树：`support-chat` 是整次请求，用时 1.94 秒；下面依次是检索帮助中心（`search-help-center`，0.23 秒）和生成回答（`generate-reply`，1.68 秒）。右边是选中的“生成回答”这一步，从上到下是系统提示词（System）、检索到的文章标题和用户问题（User）、模型的回答（Assistant）。*

看懂这棵树，只需要知道四个概念：

- **Trace**（追踪记录）：一次完整的请求，从用户提问到机器人给出回答。
- **Observation**（观测步骤）：请求里的每一步，比如一次检索、一次模型调用、一次工具调用。步骤里面还可以嵌套步骤，所以最后会形成一棵树。
- **Session**（会话）：把同一个用户连续聊的多轮请求归到一起。如果机器人是在第五轮答错的，你就可以往前翻，看看是不是前几轮带偏了它。
- **Score**（评分）：给某次回答打的分数，可以来自用户点的赞和踩，也可以来自人工标注、代码规则或另一个模型。

这很像查快递。只看“未送达”，你并不知道问题出在哪里；点开物流详情，看到包裹在哪个中转站被分错了方向，才知道应该去找谁处理。

## 模型调用换一行 import，其他步骤要自己标记

如果你用的是 OpenAI 的 Python SDK，只要把导入的那一行换掉，模型调用就会被自动记录。DeepSeek 等兼容 OpenAI 接口格式的模型，也可以用同样的方式接入。

不过只换这一行，Langfuse 只能看到模型调用，看不到你自己写的检索函数。上面例子里的错误正好出在检索这一步，所以还需要用 `@observe` 把它标记出来：

```python
import os
from langfuse import observe, propagate_attributes
from langfuse.openai import OpenAI  # 原来是 from openai import OpenAI

client = OpenAI(
    base_url="https://api.deepseek.com",
    api_key=os.environ["DEEPSEEK_API_KEY"],
)

@observe(as_type="retriever")
def search_docs(question: str) -> list[str]:
    return ["《退换货规则》..."]  # 实际项目里这里查询知识库

@observe()
def answer(question: str, session_id: str) -> str:
    with propagate_attributes(session_id=session_id):
        docs = search_docs(question)
        response = client.chat.completions.create(
            model="deepseek-flash",
            messages=[
                {"role": "system", "content": f"只根据资料回答: {docs}"},
                {"role": "user", "content": question},
            ],
        )
        return response.choices[0].message.content
```

运行之前，先用 `pip install langfuse openai` 安装依赖，再把 Langfuse 项目的公钥、私钥和服务地址配置到环境变量里。`answer` 调用了 `search_docs` 和模型，Langfuse 会按照这个调用关系自动生成上面那棵树。

记录是在后台分批发送的，正常情况下不会让用户多等。但如果你写的是跑完就退出的脚本，**结束之前要调用一次 `get_client().flush()`**（`get_client` 同样从 `langfuse` 导入），否则最后一批记录可能还没有发出去，程序就已经结束了。

如果你用的是 LangChain、Dify 这类框架或平台，它们有现成的集成。比如 Dify，在应用的监测设置里填上 Langfuse 的密钥就能接入，不需要写代码。

## 答错、变慢、变贵，分别看哪里？

记录多了以后，不可能一条一条地看，可以带着问题去筛选：

| 问题 | 先看什么 | 常见原因 |
|------|------|------|
| 答错了 | 低分或被用户点踩的记录，再看检索结果和模型的完整输入 | 资料过期、没有检索到、提示词有歧义 |
| 变慢了 | 树里耗时最长的那一步 | 工具接口慢、输出太长、Agent 多绕了几轮 |
| 变贵了 | 按模型、用户或功能汇总的 token 和花费 | 历史对话越带越长、简单任务用了贵的模型 |

看花费时要注意，Langfuse 是用 token 用量乘以模型单价算出来的。常见模型的单价已经内置了，但如果你用的是自己部署的模型，或者拿到了折扣价，就需要自己填写单价，**否则看到的金额可能和账单对不上**。

![Langfuse 的花费看板](images/02-cost-dashboard.jpg)
*图注：Langfuse 官方文档里的花费看板示例。上排中间是按模型统计的花费（Cost by Model Name），下排从左到右是花费最高的用户（Top 20 Users）、请求类型（Use Cases，按 Trace 统计）和步骤（Use Cases，按 Observation 统计）。哪一根柱子特别高，就先从哪里查起。*

## 提示词可以单独更新，不用重新发布代码

清理完旧文档，你可能还想在提示词里加一句：“如果资料之间有冲突，以生效日期最新的为准。”如果提示词写在代码里，改这一句话也要重新发布一次。

Langfuse 可以把提示词放在平台上管理，每次修改都会生成一个新版本，程序默认读取带有 `production` 标签的那一版。想上线新版本，就把标签移过去；发现效果变差了，再把标签移回旧版本。这样一来，运营、产品这些不写代码的同事也能参与修改提示词。

![在 Langfuse 里把新版提示词切换到线上](images/03-promote-prompt-label.jpg)
*图注：Langfuse 官方演示里切换提示词版本的画面。左边是历史版本，线上正在使用的是带 `production` 标签的第 9 版；右边给最新的第 12 版勾选了 `production`，点击红色按钮之后，标签就会从第 9 版移到第 12 版。*

方便的同时，也少了代码发布时的那道检查，有权限的人移动一下标签，就会影响线上的所有用户。所以更稳妥的做法是，**先用测试题跑一遍新版本，再移动标签**。另外，SDK 默认会把提示词缓存 60 秒，切换之后不会立刻在所有机器上生效。

如果你的提示词很少改动，而且只有开发者会改，那么继续放在代码仓库里用 Git 管理就够了。

## 把这次答错的记录变成一道测试题

修好之后，还要防止同样的错误再次出现。在 Langfuse 里，可以直接把出错的那条记录加进**数据集**（Dataset），它就成了一道测试题。以后每次修改，都用这批题跑一次**实验**（Experiment），再对比前后两次的分数。

这里有两个地方容易出错：

- **标准答案要自己改对**。从记录添加测试题时，系统会把当时的输出预填成标准答案。而这条记录本来就是答错的，如果直接保存，就等于把错误答案当成了标准。
- **要测对范围**。在网页上直接跑的实验，测的是提示词和模型的组合，不会运行你自己的检索代码。像这次的错误出在检索上，就需要用 SDK 把整个 `answer` 流程跑一遍，才能验证是不是真的修好了。

![把一条记录添加到数据集的弹窗](images/04-dataset-expected-output.jpg)
*图注：Langfuse 官方演示里把一条记录加入数据集的弹窗。上面的 Input 是当时发给模型的内容，下面的 Expected output 是标准答案，里面已经预填了模型当时的回答。如果当时答错了，就要先在这里改成正确答案，再点击右下角的 Add to dataset。*

需要注意的是，Langfuse 提供的是存题、跑题和对比分数的地方，**什么样的回答才算对，还是要由懂业务的人来定**。

![动画：错答案直接盖成标准答案，答对的反而被判错；先改对再盖章才行](images/01-stamp-answer.gif)

## 用云端版还是自己部署？

**云端版**注册之后就能用。免费的 Hobby 版每月包含 5 万个计费单位，可以查看最近 30 天的数据，最多 2 个用户；Core 版每月 29 美元（约 200 元人民币），包含 10 万个单位，可以查看 90 天的数据，不限用户数。

这里的“单位”不等于请求次数，每个 trace、每个 observation、每个 score 都各算一个。假设你的 Agent 处理一次请求要走 8 步，再加一个评分，那就是 1 + 8 + 1 = 10 个单位，**5 万个单位大约只够 5000 次请求**。Agent 的步骤越多，额度用得就越快。

**自己部署**的开源版不收费，也不限制用量，核心代码采用 MIT 协议，少数企业功能需要另外购买授权。但免费不等于省事，除了 Langfuse 自己的网页服务和后台任务服务，你还要维护 PostgreSQL、ClickHouse、Redis 和对象存储。用 Docker Compose 可以在一台机器上全部启动，官方建议至少 4 核 CPU、16 GB 内存和 100 GB 硬盘，而且这种方式只适合本地使用和测试，没有高可用和备份，正式环境推荐用 Kubernetes 来部署。

不管选哪一种，上线之前一定要先处理隐私问题。Langfuse 会记录模型的完整输入和输出，用户在对话里发过的手机号、地址、订单号也会一起被存下来。SDK 支持在数据发送之前先做**脱敏**，也就是把敏感内容删除或替换掉，但规则需要你自己来写。云端版可以选择的欧盟、美国、日本等区域都在境外，如果你的业务要求数据不能出境，就应该选择自己部署，或者使用国内的平台。

## 和 LangSmith、扣子罗盘怎么选？

这几个平台都能做调用记录、评测和提示词管理，主要的差别在部署方式和生态上：

- **Langfuse**：不绑定开发框架，开源版就可以自己部署。适合技术栈比较杂，或者想把数据留在自己服务器上的团队。
- **LangSmith**：LangChain 公司的商业平台，和 LangChain、LangGraph 配合得最紧密，不用 LangChain 的应用也能接入。免费版每月包含 5000 条 trace，只能 1 个人用；自己部署需要购买企业版。如果你的项目本来就建立在 LangChain 上，又能接受云端服务，用它会更省事。
- **扣子罗盘**（Coze Loop）：字节跳动的平台，有在线版，也有采用 Apache 2.0 协议、可以自己部署的开源版，开源版提供的是核心基础功能。适合在用火山方舟的模型，或者希望找一个国内方案的团队。不过扣子的企业版套餐已经从 2026 年 11 月 30 日起暂停接受新客户，公告里没有提到罗盘会不会受影响，如果打算长期使用，建议优先考虑开源版。

比较免费额度时，不要直接拿 5 万和 5000 来比。LangSmith 的一条 trace 可以包含很多个步骤，而 Langfuse 会把步骤也算进去。按照前面一次请求 10 个单位的例子，两边的免费额度其实差不多。

如果你只是写一个自己用的小脚本，每天调用几十次模型，那么把输入和输出存到本地文件里就足够了，暂时不需要这类平台。当你的应用开始有真实用户，或者一次请求里包含检索、工具调用等好几个步骤时，再接入会更合适。

## 时效性提醒

调用记录、数据集和评分这套思路已经比较稳定了，下面这些内容变化比较快：

- **价格和免费额度**：包括计费单位的算法，以各家的定价页为准
- **SDK 写法**：Langfuse 的 SDK 经历过几次大版本更新，网上的旧教程不一定能直接运行，目前 Python SDK 要求 Python 3.11 及以上
- **扣子罗盘的在线版**：扣子的企业套餐正在调整，使用之前先看官方的最新公告
- **新功能**：Langfuse 的 AI 网关、技能管理等功能还在测试阶段

**建议**：动手之前先看官方文档：

- 官方文档：https://langfuse.com/docs
- GitHub：https://github.com/langfuse/langfuse

**相关阅读**：

- [3分钟搞懂Evals](../../07-agent-engineering/09-evals/README.md) - 测试题怎么攒、分数怎么判
- [3分钟搞懂LangChain](../14-langchain/README.md) - LangSmith 背后的公司和开发框架
- [3分钟搞懂RAG检索增强](../../02-core-capabilities/04-rag/README.md) - 文中客服机器人先检索再回答的做法
- [3分钟搞懂Agent Loop](../../07-agent-engineering/01-agent-loop/README.md) - 为什么 Agent 处理一次请求会有很多步
- [3分钟搞懂Dify和扣子](../13-dify-and-coze/README.md) - 不写代码搭建 AI 应用的平台

**资料来源**：

- Langfuse 文档，Core Concepts（数据模型）：https://langfuse.com/docs/observability/data-model
- Langfuse 文档，Get Started with Tracing：https://langfuse.com/docs/observability/get-started
- Langfuse 文档，Instrumentation：https://langfuse.com/docs/observability/sdk/instrumentation
- Langfuse 文档，DeepSeek 接入：https://langfuse.com/integrations/model-providers/deepseek
- Langfuse 文档，Dify 接入：https://langfuse.com/integrations/no-code/dify
- Langfuse 文档，Token & Cost Tracking（花费看板图出处）：https://langfuse.com/docs/observability/features/token-and-cost-tracking
- Langfuse 文档，提示词版本管理（切换版本画面出处，截自官方演示视频）：https://langfuse.com/docs/prompt-management/features/prompt-version-control
- Langfuse 文档，提示词缓存：https://langfuse.com/docs/prompt-management/features/caching
- Langfuse 文档，评估概览：https://langfuse.com/docs/evaluation/overview
- Langfuse 文档，Datasets（客服问答记录、添加测试题画面出处，截自官方演示视频）：https://langfuse.com/docs/evaluation/experiments/datasets
- Langfuse 文档，Experiments via UI：https://langfuse.com/docs/evaluation/experiments/experiments-via-ui
- Langfuse 文档，Billable Units：https://langfuse.com/docs/administration/billable-units
- Langfuse 文档，Masking：https://langfuse.com/docs/observability/features/masking
- Langfuse 文档，Docker Compose 部署：https://langfuse.com/self-hosting/deployment/docker-compose
- Langfuse 定价页：https://langfuse.com/pricing
- Langfuse 自部署定价页：https://langfuse.com/pricing-self-host
- Langfuse LICENSE：https://github.com/langfuse/langfuse/blob/main/LICENSE
- Langfuse 博客，加入 ClickHouse（2026-01-16）：https://langfuse.com/blog/joining-clickhouse
- LangSmith 定价页：https://www.langchain.com/pricing
- LangSmith 文档，Self-hosted：https://docs.langchain.com/langsmith/self-hosted
- Coze Loop GitHub 仓库：https://github.com/coze-dev/coze-loop
- 扣子官方文档，企业版套餐停售公告（2026-10-29）：https://docs.coze.cn/enterprise-plan-discontinuation-notice

---

← 上一篇：[3分钟搞懂LangChain](../14-langchain/README.md) ｜ [返回目录](../README.md)
