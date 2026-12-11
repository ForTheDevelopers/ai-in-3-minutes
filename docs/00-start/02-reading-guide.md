# 阅读指南

## 全书结构

全书共 10 章、110 篇文章，正文合计约 38 万字。每篇讲透一个概念、一个模型、一家公司或者一款产品，多数文章的正文在 2000 到 5000 字之间，读完一篇大约需要 5 到 10 分钟。书名里的“3 分钟”是这个系列的名字，代表的是写法：每篇只讲一件事，开头就讲清楚它是什么。

| 章 | 名称 | 篇数 | 定位 |
|----|------|------|------|
| 第 1 章 | AI 基础 | 9 | 神经网络、Transformer、大语言模型、Token、提示词这些全书都会用到的基本概念 |
| 第 2 章 | AI 核心能力 | 8 | AI 现在能做哪几类事：生成、理解语言和图像、依据资料回答、自己完成任务 |
| 第 3 章 | 主流模型 | 14 | 13 个主流模型系列的版本、档位、价格和许可证，以及开源大模型总览 |
| 第 4 章 | AI 公司生态 | 18 | 9 家海外公司、国内版图和 8 家国内公司的商业逻辑 |
| 第 5 章 | AI 垂直应用 | 8 | 搜索、办公、翻译、图像、视频、声音、音乐、数字人八类应用 |
| 第 6 章 | AI 技术进阶 | 13 | 推理模型、幻觉、Embedding、算力、微调、量化、对齐、Prompt 注入等进阶技术 |
| 第 7 章 | Agent 工程 | 13 | Agent 内部的循环、工具、上下文、记忆、Harness、沙箱、评测和协议 |
| 第 8 章 | AI 智能体产品 | 6 | 普通人可以直接使用的个人智能体和通用智能体产品 |
| 第 9 章 | AI 开发工具 | 15 | AI 编程工具、本地运行模型的工具、搭建 AI 应用的平台和框架 |
| 第 10 章 | AI 商业与伦理 | 6 | 商业模式、新职业、AI 搜索优化、就业影响、一人公司和监管政策 |

每章的开头都有一篇“本章导读”，用一张表列出本章所有文章，并说明章内的阅读顺序和与其他章的关系。拿不准从哪里读起时，先翻对应章的导读。

## 章节之间的关系

全书可以看成一条主线加几条支线。

主线讲的是 AI 技术从原理一路走到能自己干活的 Agent：

```
第 1 章 AI 基础
    → 第 2 章 AI 核心能力
        → 第 6 章 AI 技术进阶
            → 第 7 章 Agent 工程
                → 第 8 章 AI 智能体产品
```

支线可以在读完第 1 章之后，按兴趣随时插进来读：

- **第 3 章主流模型**和**第 4 章 AI 公司生态**互相对应，一个讲模型怎么用，一个讲公司为什么这样做，适合对照着读
- **第 5 章 AI 垂直应用**是第 2 章各项能力落到具体产品上的样子，读完第 2 章再读最顺
- **第 9 章 AI 开发工具**面向开发者。编程 Agent 的工作原理在第 7 章，按顺序读下来会更容易看懂这些工具的权限和配置；如果只想上手某个工具，也可以直接翻到对应的篇目
- **第 10 章 AI 商业与伦理**和技术细节关系不大，任何时候都可以读

## 按读者选一条路线

如果你没有时间通读全书，可以从下面五条路线里选一条。每条路线都是按顺序排好的，前一篇讲过的概念，后一篇会直接用到。

### 路线一：零基础，先建立对 AI 的整体认识

适合第一次系统了解 AI、不打算写代码的读者，共 10 篇。

1. [3分钟搞懂大语言模型](../01-basics/04-llm/README.md)
2. [3分钟搞懂生成式AI](../02-core-capabilities/01-generative-ai/README.md)
3. [3分钟搞懂Token和上下文](../01-basics/06-token-and-context/README.md)
4. [3分钟搞懂Prompt工程](../01-basics/07-prompt-engineering/README.md)
5. [3分钟搞懂AI幻觉](../06-advanced/04-hallucination/README.md)
6. [3分钟搞懂推理模型](../06-advanced/01-reasoning-models/README.md)
7. [3分钟搞懂AI Agent](../02-core-capabilities/05-ai-agent/README.md)
8. [3分钟搞懂AI搜索引擎](../05-applications/01-ai-search/README.md)
9. [3分钟搞懂中国AI公司版图](../04-ecosystem/10-china-ai-landscape/README.md)
10. [3分钟搞懂AGI](../01-basics/09-agi/README.md)

读完这条路线，你能说清 ChatGPT 这类产品是怎么工作的、为什么会说错、该怎么用好，也能看懂新闻里大部分关于 AI 的说法。

### 路线二：职场人，把 AI 用在日常工作里

适合想用 AI 提高工作效率的职场人，共 10 篇。

1. [3分钟搞懂Prompt工程](../01-basics/07-prompt-engineering/README.md)
2. [3分钟搞懂AI幻觉](../06-advanced/04-hallucination/README.md)
3. [3分钟搞懂深度研究(Deep Research)](../02-core-capabilities/06-deep-research/README.md)
4. [3分钟搞懂AI搜索引擎](../05-applications/01-ai-search/README.md)
5. [3分钟搞懂AI办公助手](../05-applications/02-ai-office-assistant/README.md)
6. [3分钟搞懂AI翻译](../05-applications/03-ai-translation/README.md)
7. [3分钟搞懂AI图像生成](../05-applications/04-ai-image-generation/README.md)
8. [3分钟搞懂个人智能体](../08-ai-agent-products/04-personal-agent/README.md)
9. [3分钟搞懂WorkBuddy](../08-ai-agent-products/02-workbuddy/README.md)
10. [3分钟搞懂AI就业影响](../10-business-ethics/04-ai-and-jobs/README.md)

读完这条路线，你会知道哪些工作可以直接交给 AI、该选哪类产品、AI 的产出哪里需要自己核对，以及 AI 对自己的岗位可能有什么影响。

### 路线三：开发者，做一个 AI 应用

适合想调用模型 API、开发 AI 应用的开发者，共 12 篇。

1. [3分钟搞懂大语言模型](../01-basics/04-llm/README.md)
2. [3分钟搞懂Token和上下文](../01-basics/06-token-and-context/README.md)
3. [3分钟搞懂Prompt工程](../01-basics/07-prompt-engineering/README.md)
4. [3分钟搞懂工具调用(Function Calling)](../07-agent-engineering/02-function-calling/README.md)
5. [3分钟搞懂MCP](../01-basics/08-mcp/README.md)
6. [3分钟搞懂RAG检索增强](../02-core-capabilities/04-rag/README.md)
7. [3分钟搞懂Embedding嵌入](../06-advanced/05-embedding/README.md)
8. [3分钟搞懂向量数据库](../06-advanced/06-vector-database/README.md)
9. [3分钟搞懂提示词缓存(Prompt Caching)](../07-agent-engineering/05-prompt-caching/README.md)
10. [3分钟搞懂LangChain](../09-dev-tools/14-langchain/README.md)
11. [3分钟搞懂Evals(AI评测)](../07-agent-engineering/09-evals/README.md)
12. [3分钟搞懂Langfuse](../09-dev-tools/15-langfuse/README.md)

读完这条路线，你会知道一个 AI 应用由哪些部分组成、怎样控制成本、怎样判断改动之后效果是变好还是变差。

### 路线四：Agent 工程师，让 AI 自己把活干完

适合要开发 Agent，或者想深入理解编程 Agent、智能体产品原理的读者，共 13 篇。建议先读完路线三的前五篇。

1. [3分钟搞懂AI Agent](../02-core-capabilities/05-ai-agent/README.md)
2. [3分钟搞懂Agent Loop](../07-agent-engineering/01-agent-loop/README.md)
3. [3分钟搞懂上下文工程](../07-agent-engineering/03-context-engineering/README.md)
4. [3分钟搞懂Skills](../07-agent-engineering/04-skills/README.md)
5. [3分钟搞懂Agent记忆系统](../07-agent-engineering/06-agent-memory/README.md)
6. [3分钟搞懂Harness](../07-agent-engineering/07-harness/README.md)
7. [3分钟搞懂Prompt注入攻击](../06-advanced/13-prompt-injection/README.md)
8. [3分钟搞懂Agent沙箱与权限](../07-agent-engineering/08-sandbox-and-permissions/README.md)
9. [3分钟搞懂Evals(AI评测)](../07-agent-engineering/09-evals/README.md)
10. [3分钟搞懂多智能体协作](../07-agent-engineering/10-multi-agent/README.md)
11. [3分钟搞懂A2A协议](../07-agent-engineering/11-a2a/README.md)
12. [3分钟搞懂Claude Code](../09-dev-tools/06-claude-code/README.md)
13. [3分钟搞懂OpenClaw](../08-ai-agent-products/01-openclaw/README.md)

读完这条路线，你能看懂一个 Agent 从循环到权限的完整构成，也能判断一款智能体产品的设计取舍。

### 路线五：行业视角，看懂 AI 的生意

适合关注 AI 行业动态的产品经理、投资者和创业者，共 12 篇。

1. [3分钟搞懂训练和推理](../01-basics/05-training-and-inference/README.md)
2. [3分钟搞懂AI算力和GPU](../06-advanced/07-compute-and-gpu/README.md)
3. [3分钟搞懂英伟达（NVIDIA）](../04-ecosystem/09-nvidia/README.md)
4. [3分钟搞懂AI商业模式](../10-business-ethics/01-ai-business-models/README.md)
5. [3分钟搞懂OpenAI](../04-ecosystem/01-openai/README.md)
6. [3分钟搞懂Anthropic](../04-ecosystem/02-anthropic/README.md)
7. [3分钟搞懂Google AI](../04-ecosystem/03-google-ai/README.md)
8. [3分钟搞懂中国AI公司版图](../04-ecosystem/10-china-ai-landscape/README.md)
9. [3分钟搞懂DeepSeek](../04-ecosystem/15-deepseek/README.md)
10. [3分钟搞懂开源大模型](../03-models/14-open-source-llm/README.md)
11. [3分钟搞懂FDE(前向部署工程师)](../10-business-ethics/02-fde/README.md)
12. [3分钟搞懂AI监管政策](../10-business-ethics/06-ai-regulation/README.md)

读完这条路线，你会理解算力成本怎样决定 AI 公司的定价和融资，国内外主要玩家各自的打法，以及开源、监管这些变量对行业的影响。

## 每篇文章的组成

每篇文章的结构会按内容来安排，不套用固定的小节，但都会包含下面几部分：

- **一句话定义**：开头一两段就讲清楚“它是什么”，读完开头就能知道这篇值不值得继续读
- **类比或真实案例**：用日常能见到的东西，或者真实发生的事情来解释概念
- **能力边界和风险**：说清楚它做不到什么、容易在哪里出错，不夸大 AI 的能力
- **国内可用的方案**：讲到海外产品时，会补充国内能用的同类产品或接入方式
- **相关阅读**：文末列出和本篇关系最紧密的几篇文章，方便顺着读下去
- **资料来源**：文末列出本篇引用的官方公告、论文、财报和权威报道

## 标识的含义

每篇文章的开头都标有难度和更新日期。

| 标识 | 含义 |
|------|------|
| ⭐ 入门 | 不需要任何背景，直接可以读 |
| ⭐⭐ 中级 | 最好先了解第 1 章的基本概念 |
| ⭐⭐⭐ 进阶 | 需要一定的技术背景，部分内容涉及原理和代码 |
| 更新日期 | 这篇文章的信息核对到哪一天，日期之后的变化没有反映在文中 |

文中的数字，比如价格、用户数、跑分、融资额，都来自文末列出的资料来源。正文里为了阅读流畅，一般不在每个数字后面标出处，需要核对时请查看文末的资料来源。

## 配合线上版阅读

这本书有离线的电子书版本，也有线上版本。电子书内容定稿于 2026 年 12 月；AI 领域变化很快，线上版本会持续更新和修订，地址是：

- **网站**：https://devclub.cc/series/3min-ai
- **GitHub**：https://github.com/ForTheDevelopers/ai-in-3-minutes

建议的用法是：用电子书系统地读一遍，建立完整的知识框架；遇到要做决定的事情，比如选模型、买套餐、选工具，再到线上版查看最新内容，或者直接去官方页面确认。

---

← 上一篇：[前言](./01-preface.md) ｜ [返回首页](../../README.md) ｜ 下一篇：[版本说明](./03-about-this-edition.md) →
