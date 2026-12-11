<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/brand/banner-dark.png">
    <img src="./assets/brand/banner-light.png" width="720" alt="3分钟搞懂AI：花几分钟，把一个 AI 概念真正弄明白">
  </picture>

  [![License](https://img.shields.io/badge/license-CC%20BY--NC--SA%204.0-blue)](./LICENSE)
  [![GitHub stars](https://img.shields.io/github/stars/ForTheDevelopers/ai-in-3-minutes)](https://github.com/ForTheDevelopers/ai-in-3-minutes/stargazers)
  [![Last commit](https://img.shields.io/github/last-commit/ForTheDevelopers/ai-in-3-minutes)](https://github.com/ForTheDevelopers/ai-in-3-minutes/commits/main)

  简体中文 | English（筹备中）
</div>

---

## 这是什么

「3分钟搞懂AI」是一套 AI 概念科普文章，用大白话和生活里的类比，把 AI 领域常见的概念一个一个讲清楚：从神经网络、大模型这些基础原理，到主流模型和公司、AI 编程工具，再到 Agent 工程。

名字里的「3 分钟」不是计时器，而是一个目标：**用尽量短的时间，让你对一个概念有清楚、靠谱的认识**。概念有大有小，像 Token 这样的几分钟就能读完，像 LangChain、主流模型这样信息量大的会写得长一些，但都只讲理解它必需的部分。

目前收录 10 章、107 篇文章。

## 每篇文章怎么读

每篇文章的结构都一样，读过一篇，后面的就知道从哪看起：

| 部分 | 能看到什么 |
|------|------|
| 一句话定义 | 先用一句话说清它是什么 |
| 打个比方 | 用一个生活里的场景类比，帮你建立直觉 |
| 核心要点 | 理解这个概念必须知道的几件事，配图示意 |
| 时效性提醒 | 哪些信息容易过时，以哪里的官方信息为准 |

文章开头标了难度和更新日期：⭐ 入门，零基础可读；⭐⭐ 中级，知道一些基础概念更好；⭐⭐⭐ 进阶，需要一定技术背景。

## 适合谁读

- **刚开始接触 AI 的人**：不知道从哪下手，可以按下面的阅读路径从头读起
- **职场人**：会议上、新闻里冒出来的新词，花几分钟弄明白是什么、和自己有没有关系
- **开发者**：想做 AI 应用或 Agent，先把 RAG、上下文工程、工具调用这些概念理顺
- **需要给别人讲 AI 的人**：每篇的类比和配图，可以直接拿去给同事、家人或学生讲

## 目录

| 章节 | 讲什么 | 文章 |
|------|--------|------|
| [01 · AI基础](./docs/01-basics/)<br>9 篇 | 打基础：神经网络、Transformer、大模型是怎么回事，再到 MCP 和 AGI | [神经网络](./docs/01-basics/01-neural-network/README.md) · [深度学习](./docs/01-basics/02-deep-learning/README.md) · [Transformer](./docs/01-basics/03-transformer/README.md) · [大语言模型](./docs/01-basics/04-llm/README.md) · [训练和推理](./docs/01-basics/05-training-and-inference/README.md) · [Token和上下文](./docs/01-basics/06-token-and-context/README.md) · [Prompt工程](./docs/01-basics/07-prompt-engineering/README.md) · [MCP](./docs/01-basics/08-mcp/README.md) · [AGI](./docs/01-basics/09-agi/README.md) |
| [02 · AI核心能力](./docs/02-core-capabilities/)<br>8 篇 | AI 能做什么：生成内容、理解语言和图像、检索资料、自己动手干活 | [生成式AI](./docs/02-core-capabilities/01-generative-ai/README.md) · [自然语言处理](./docs/02-core-capabilities/02-nlp/README.md) · [计算机视觉](./docs/02-core-capabilities/03-computer-vision/README.md) · [RAG检索增强](./docs/02-core-capabilities/04-rag/README.md) · [AI Agent](./docs/02-core-capabilities/05-ai-agent/README.md) · [深度研究](./docs/02-core-capabilities/06-deep-research/README.md) · [Computer Use](./docs/02-core-capabilities/07-computer-use/README.md) · [具身智能](./docs/02-core-capabilities/08-embodied-ai/README.md) |
| [03 · 主流模型](./docs/03-models/)<br>14 篇 | 海内外主流大模型各自的特点和怎么选 | [GPT系列](./docs/03-models/01-gpt/README.md) · [Claude](./docs/03-models/02-claude/README.md) · [Gemini](./docs/03-models/03-gemini/README.md) · [Grok](./docs/03-models/04-grok/README.md) · [Llama](./docs/03-models/05-llama/README.md) · [DeepSeek模型](./docs/03-models/06-deepseek-models/README.md) · [Qwen](./docs/03-models/07-qwen/README.md) · [豆包大模型](./docs/03-models/08-doubao/README.md) · [Kimi](./docs/03-models/09-kimi/README.md) · [GLM](./docs/03-models/10-glm/README.md) · [MiniMax模型](./docs/03-models/11-minimax-models/README.md) · [文心大模型](./docs/03-models/12-ernie/README.md) · [混元](./docs/03-models/13-hunyuan/README.md) · [开源大模型](./docs/03-models/14-open-source-llm/README.md) |
| [04 · AI技术进阶](./docs/04-advanced/)<br>13 篇 | 往底层再走一步：推理、多模态、幻觉、向量检索、微调压缩、对齐与安全 | [推理模型](./docs/04-advanced/01-reasoning-models/README.md) · [思维链](./docs/04-advanced/02-chain-of-thought/README.md) · [多模态AI](./docs/04-advanced/03-multimodal-ai/README.md) · [AI幻觉](./docs/04-advanced/04-hallucination/README.md) · [Embedding](./docs/04-advanced/05-embedding/README.md) · [向量数据库](./docs/04-advanced/06-vector-database/README.md) · [算力和GPU](./docs/04-advanced/07-compute-and-gpu/README.md) · [微调和LoRA](./docs/04-advanced/08-fine-tuning-and-lora/README.md) · [强化学习(RLHF)](./docs/04-advanced/09-rlhf/README.md) · [蒸馏](./docs/04-advanced/10-distillation/README.md) · [模型量化](./docs/04-advanced/11-quantization/README.md) · [AI对齐](./docs/04-advanced/12-alignment/README.md) · [Prompt注入攻击](./docs/04-advanced/13-prompt-injection/README.md) |
| [05 · AI公司生态](./docs/05-ecosystem/)<br>18 篇 | AI 行业的主要玩家，海外和国内各是什么格局 | [OpenAI](./docs/05-ecosystem/01-openai/README.md) · [Anthropic](./docs/05-ecosystem/02-anthropic/README.md) · [Google AI](./docs/05-ecosystem/03-google-ai/README.md) · [Meta AI](./docs/05-ecosystem/04-meta-ai/README.md) · [微软AI](./docs/05-ecosystem/05-microsoft-ai/README.md) · [xAI（SpaceXSI）](./docs/05-ecosystem/06-xai/README.md) · [Mistral AI](./docs/05-ecosystem/07-mistral-ai/README.md) · [Midjourney](./docs/05-ecosystem/08-midjourney/README.md) · [英伟达（NVIDIA）](./docs/05-ecosystem/09-nvidia/README.md) · [中国AI公司版图](./docs/05-ecosystem/10-china-ai-landscape/README.md) · [字节跳动AI（豆包）](./docs/05-ecosystem/11-bytedance-ai/README.md) · [阿里AI](./docs/05-ecosystem/12-alibaba-ai/README.md) · [腾讯AI](./docs/05-ecosystem/13-tencent-ai/README.md) · [百度AI](./docs/05-ecosystem/14-baidu-ai/README.md) · [DeepSeek](./docs/05-ecosystem/15-deepseek/README.md) · [智谱(GLM)](./docs/05-ecosystem/16-zhipu/README.md) · [月之暗面(Kimi)](./docs/05-ecosystem/17-moonshot-ai/README.md) · [MiniMax(海螺AI)](./docs/05-ecosystem/18-minimax/README.md) |
| [06 · AI垂直应用](./docs/06-applications/)<br>8 篇 | AI 落到搜索、办公、翻译、图像视频音乐生成等具体场景里的样子 | [AI搜索引擎](./docs/06-applications/01-ai-search/README.md) · [AI办公助手](./docs/06-applications/02-ai-office-assistant/README.md) · [AI翻译](./docs/06-applications/03-ai-translation/README.md) · [AI图像生成](./docs/06-applications/04-ai-image-generation/README.md) · [AI视频生成](./docs/06-applications/05-ai-video-generation/README.md) · [AI声音克隆](./docs/06-applications/06-ai-voice-cloning/README.md) · [AI音乐生成](./docs/06-applications/07-ai-music-generation/README.md) · [AI数字人](./docs/06-applications/08-ai-digital-human/README.md) |
| [07 · AI开发工具](./docs/07-dev-tools/)<br>13 篇 | 开发者常用的 AI 编程工具、模型平台和应用开发框架 | [Vibe Coding](./docs/07-dev-tools/01-vibe-coding/README.md) · [AI代码助手](./docs/07-dev-tools/02-ai-code-assistant/README.md) · [Cursor](./docs/07-dev-tools/03-cursor/README.md) · [Trae](./docs/07-dev-tools/04-trae/README.md) · [国产AI编程工具](./docs/07-dev-tools/05-chinese-ai-coding-tools/README.md) · [Claude Code](./docs/07-dev-tools/06-claude-code/README.md) · [Codex](./docs/07-dev-tools/07-codex/README.md) · [OpenCode](./docs/07-dev-tools/08-opencode/README.md) · [Pi](./docs/07-dev-tools/09-pi/README.md) · [Hugging Face](./docs/07-dev-tools/10-hugging-face/README.md) · [Ollama](./docs/07-dev-tools/11-ollama/README.md) · [Dify和扣子](./docs/07-dev-tools/12-dify-and-coze/README.md) · [LangChain](./docs/07-dev-tools/13-langchain/README.md) |
| [08 · AI商业伦理](./docs/08-business-ethics/)<br>6 篇 | AI 公司怎么赚钱、带来哪些新岗位和社会问题、各国怎么监管 | [AI商业模式](./docs/08-business-ethics/01-ai-business-models/README.md) · [FDE](./docs/08-business-ethics/02-fde/README.md) · [GEO](./docs/08-business-ethics/03-geo/README.md) · [AI就业影响](./docs/08-business-ethics/04-ai-and-jobs/README.md) · [OPC](./docs/08-business-ethics/05-opc/README.md) · [AI监管政策](./docs/08-business-ethics/06-ai-regulation/README.md) |
| [09 · Agent工程](./docs/09-agent-engineering/)<br>13 篇 | 把 Agent 真正做出来：工具调用、上下文、记忆、评测、多 Agent 和协议 | [Agent Loop](./docs/09-agent-engineering/01-agent-loop/README.md) · [工具调用](./docs/09-agent-engineering/02-function-calling/README.md) · [上下文工程](./docs/09-agent-engineering/03-context-engineering/README.md) · [Skills](./docs/09-agent-engineering/04-skills/README.md) · [提示词缓存](./docs/09-agent-engineering/05-prompt-caching/README.md) · [Agent记忆系统](./docs/09-agent-engineering/06-agent-memory/README.md) · [Harness](./docs/09-agent-engineering/07-harness/README.md) · [Agent沙箱与权限](./docs/09-agent-engineering/08-sandbox-and-permissions/README.md) · [Evals](./docs/09-agent-engineering/09-evals/README.md) · [多智能体协作](./docs/09-agent-engineering/10-multi-agent/README.md) · [A2A协议](./docs/09-agent-engineering/11-a2a/README.md) · [Agent界面协议](./docs/09-agent-engineering/12-agent-ui-protocols/README.md) · [AI支付协议](./docs/09-agent-engineering/13-ai-payment-protocols/README.md) |
| [10 · AI智能体产品](./docs/10-ai-agent-products/)<br>5 篇 | 可以直接拿来用的 AI 智能体产品 | [OpenClaw](./docs/10-ai-agent-products/01-openclaw/README.md) · [WorkBuddy](./docs/10-ai-agent-products/02-workbuddy/README.md) · [Hermes Agent](./docs/10-ai-agent-products/03-hermes-agent/README.md) · [个人智能体](./docs/10-ai-agent-products/04-personal-agent/README.md) · [Manus](./docs/10-ai-agent-products/05-manus/README.md) |

## 推荐阅读路径

**零基础入门**：[大语言模型](./docs/01-basics/04-llm/README.md) → [Prompt工程](./docs/01-basics/07-prompt-engineering/README.md) → [生成式AI](./docs/02-core-capabilities/01-generative-ai/README.md) → [GPT系列](./docs/03-models/01-gpt/README.md) → [AI幻觉](./docs/04-advanced/04-hallucination/README.md)

**做 AI 应用**：[Token和上下文](./docs/01-basics/06-token-and-context/README.md) → [AI Agent](./docs/02-core-capabilities/05-ai-agent/README.md) → [RAG检索增强](./docs/02-core-capabilities/04-rag/README.md) → [Embedding](./docs/04-advanced/05-embedding/README.md) → [向量数据库](./docs/04-advanced/06-vector-database/README.md)

**Agent 工程**：[AI Agent](./docs/02-core-capabilities/05-ai-agent/README.md) → [Agent Loop](./docs/09-agent-engineering/01-agent-loop/README.md) → [工具调用](./docs/09-agent-engineering/02-function-calling/README.md) → [MCP](./docs/01-basics/08-mcp/README.md) → [上下文工程](./docs/09-agent-engineering/03-context-engineering/README.md) → [Skills](./docs/09-agent-engineering/04-skills/README.md) → [Evals](./docs/09-agent-engineering/09-evals/README.md)

**用好 AI 编程**：[Vibe Coding](./docs/07-dev-tools/01-vibe-coding/README.md) → [AI代码助手](./docs/07-dev-tools/02-ai-code-assistant/README.md) → [Claude Code](./docs/07-dev-tools/06-claude-code/README.md) / [Cursor](./docs/07-dev-tools/03-cursor/README.md) → [国产AI编程工具](./docs/07-dev-tools/05-chinese-ai-coding-tools/README.md)

**技术原理**：[神经网络](./docs/01-basics/01-neural-network/README.md) → [Transformer](./docs/01-basics/03-transformer/README.md) → [训练和推理](./docs/01-basics/05-training-and-inference/README.md) → [算力和GPU](./docs/04-advanced/07-compute-and-gpu/README.md) → [微调和LoRA](./docs/04-advanced/08-fine-tuning-and-lora/README.md)

**AI 生成图像和视频**：[计算机视觉](./docs/02-core-capabilities/03-computer-vision/README.md) → [生成式AI](./docs/02-core-capabilities/01-generative-ai/README.md) → [AI图像生成](./docs/06-applications/04-ai-image-generation/README.md) → [AI视频生成](./docs/06-applications/05-ai-video-generation/README.md)

## 关于时效性

AI 领域变化很快，模型版本、价格、产品功能可能几个月就变一次。每篇文章都标了更新日期，涉及具体数字和产品的地方，请以官方信息为准。发现内容过时，欢迎提 Issue 告诉我们。

## 参与贡献

发现错误、内容过时，或者想看某个概念的讲解，欢迎提 [Issue](https://github.com/ForTheDevelopers/ai-in-3-minutes/issues)。详见 [贡献指南](./CONTRIBUTING.md)。

## 关注作者

<img src="./assets/wechat-qrcode.jpg" width="160" alt="开发者Club 公众号二维码">

微信扫码关注公众号 **开发者Club**（Code · Coffee · Community），第一时间获取更新。

## License

本项目内容采用 [CC BY-NC-SA 4.0](./LICENSE) 协议：欢迎署名转载与改编，禁止商用，改编作品须以相同协议发布。

Copyright © 2026 开发者Club
