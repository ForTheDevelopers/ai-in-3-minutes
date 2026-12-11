# 附录 A：术语表

这份术语表收录了全书反复出现的核心术语。每条只用一句话解释，想了解细节，可以按箭头翻到对应的文章。同一个术语在多篇文章里出现时，只列出讲得最详细的那一篇。

术语表分成两部分：第一部分是概念、技术和协议，第二部分是模型、产品和公司的速查表。第一部分里，以英文或英文缩写为主要叫法的术语按字母排序，以中文为主要叫法的术语按拼音排序。

## 第一部分：概念、技术与协议

### 英文术语

**A**

- **A2A**（Agent2Agent）：一套开放协议，规定 Agent 之间怎么公布自己会做什么、怎么接收任务、怎么在任务中途汇报进度和反问，让不同公司做的 Agent 能互相协作。→ 见《[3分钟搞懂A2A协议](../07-agent-engineering/11-a2a/README.md)》
- **A2UI**（Agent-to-User Interface）：用来描述界面的协议，Agent 用它告诉前端要展示哪些按钮、表单这类组件。→ 见《[3分钟搞懂Agent界面协议(AG-UI/A2UI/MCP Apps)](../07-agent-engineering/12-agent-ui-protocols/README.md)》
- **ACP**（Agentic Commerce Protocol）：OpenAI 和 Stripe 联合发布的电商协议，管的是 AI 购物里“下单”这一段，不负责证明授权。→ 见《[3分钟搞懂AI支付协议(AP2/x402)](../07-agent-engineering/13-ai-payment-protocols/README.md)》
- **AG-UI**（Agent-User Interaction Protocol）：CopilotKit 发布的开源协议，负责 Agent 和前端界面之间的消息传输。→ 见《[3分钟搞懂Agent界面协议(AG-UI/A2UI/MCP Apps)](../07-agent-engineering/12-agent-ui-protocols/README.md)》
- **AGENTS.md**：放在项目里的说明文件，写明 Agent 每次干活都要遵守的规矩，比如用哪个包管理器、改完代码要跑什么检查。→ 见《[3分钟搞懂Codex](../09-dev-tools/07-codex/README.md)》
- **Agent Card**：A2A 协议里每个 Agent 公开的一份 JSON 格式“名片”，说明它是谁、会做什么、怎么联系。→ 见《[3分钟搞懂A2A协议](../07-agent-engineering/11-a2a/README.md)》
- **Agent Loop**（智能体循环）：AI 干活时“想一步、动一步、看结果、再想下一步”的反复循环，直到任务做完或者被外部叫停。→ 见《[3分钟搞懂Agent Loop](../07-agent-engineering/01-agent-loop/README.md)》
- **Agentic Engineering**（智能体工程）：Karpathy 用来和 Vibe Coding 区分开的新说法。→ 见《[3分钟搞懂Vibe Coding](../09-dev-tools/01-vibe-coding/README.md)》
- **AGI**（通用人工智能）：在绝大多数认知任务上达到普通成年人水平，遇到没见过的新问题时能边做边学、积累经验的 AI 系统。→ 见《[3分钟搞懂AGI](../01-basics/09-agi/README.md)》
- **AI Agent**（智能体）：你给它一个目标，它自己拆分步骤、调用工具去执行，再根据真实的执行结果决定下一步，直到把事情做完。→ 见《[3分钟搞懂AI Agent](../02-core-capabilities/05-ai-agent/README.md)》
- **AI 对齐**（AI Alignment）：通过定行为准则、用反馈训练、反复测试检查，让 AI 做的事符合人真正想要的，而不只是照着字面指令或评分规则去做。→ 见《[3分钟搞懂AI对齐](../06-advanced/12-alignment/README.md)》
- **AI 幻觉**（AI Hallucination）：大模型生成了读起来通顺、语气肯定，但和事实不符或者和你给的材料不符的内容。→ 见《[3分钟搞懂AI幻觉](../06-advanced/04-hallucination/README.md)》
- **AI 算力**：硬件在单位时间里能完成多少计算，以及能装下、搬动多少数据的能力，决定了模型能不能训练出来、跑多快、花多少钱。→ 见《[3分钟搞懂AI算力和GPU](../06-advanced/07-compute-and-gpu/README.md)》
- **AI 支付协议**：AI 替你付钱时，把“允许它花多少、在哪花、买什么、什么时候之前有效”写成可验证的凭证，再按约定方式付款的一套规则。→ 见《[3分钟搞懂AI支付协议(AP2/x402)](../07-agent-engineering/13-ai-payment-protocols/README.md)》
- **AP2**（Agent Payments Protocol）：Google 发布的开放协议，它不负责把钱划过去，而是负责证明这笔交易是你授权的。→ 见《[3分钟搞懂AI支付协议(AP2/x402)](../07-agent-engineering/13-ai-payment-protocols/README.md)》
- **ARC-AGI-3**：由几百个回合制小游戏组成的测试，不告诉规则也不告诉目标，考的是面对陌生环境“现学现用”的能力。→ 见《[3分钟搞懂AGI](../01-basics/09-agi/README.md)》
- **ASI**（超级人工智能）：在几乎所有领域都远远超过最顶尖人类的 AI。→ 见《[3分钟搞懂AGI](../01-basics/09-agi/README.md)》
- **AWQ**：一种量化方法，先找出对结果影响大的那一小部分权重通道并放大，再统一量化，减少精度损失。→ 见《[3分钟搞懂AI模型量化](../06-advanced/11-quantization/README.md)》

**B–C**

- **BM25**：一种经典的关键词检索方法，常和向量检索一起组成混合检索。→ 见《[3分钟搞懂向量数据库](../06-advanced/06-vector-database/README.md)》
- **CLAUDE.md**：放在项目根目录的 Markdown 文件，Claude Code 每次启动都会先读一遍，用来记录项目的规矩和背景。→ 见《[3分钟搞懂Claude Code](../09-dev-tools/06-claude-code/README.md)》
- **CLIP**：OpenAI 在 2021 年发布的模型，用约 4 亿对“图片 + 配文”训练，学会判断一张图和一段文字是不是在说同一件事。→ 见《[3分钟搞懂计算机视觉](../02-core-capabilities/03-computer-vision/README.md)》
- **CNN**（卷积神经网络）：一种擅长处理图片的神经网络结构。→ 见《[3分钟搞懂神经网络](../01-basics/01-neural-network/README.md)》
- **Computer Use**（也叫 GUI Agent）：让 AI 通过屏幕截图看懂界面，再给出点击、输入、按快捷键这样的操作指令，用来操作没有 API 的软件。→ 见《[3分钟搞懂Computer Use(电脑操作AI)](../02-core-capabilities/07-computer-use/README.md)》
- **CUDA**：英伟达在 2006 年推出的并行计算平台，是它的 GPU 难以被替代的重要原因。→ 见《[3分钟搞懂英伟达（NVIDIA）](../04-ecosystem/09-nvidia/README.md)》

**D–F**

- **DOM**：网页的结构数据，程序可以直接从里面拿到每个按钮的文字和位置，Computer Use 常优先读它，读不到再看截图。→ 见《[3分钟搞懂Computer Use(电脑操作AI)](../02-core-capabilities/07-computer-use/README.md)》
- **DPO**（直接偏好优化）：把“训练奖励模型 + 强化学习”两步合成一步，直接用“回答 A 比回答 B 好”的成对数据训练模型。→ 见《[3分钟搞懂强化学习(RLHF)](../06-advanced/09-rlhf/README.md)》
- **Embedding**（嵌入）：用模型把一段内容转换成一串固定长度的数字（向量），让程序能按意思计算两段内容是否相近。→ 见《[3分钟搞懂Embedding嵌入](../06-advanced/05-embedding/README.md)》
- **Evals**（评测）：为 AI 应用准备一批测试题和判分规则，每次改动之后跑一遍，用分数判断效果是变好还是变差。→ 见《[3分钟搞懂Evals(AI评测)](../07-agent-engineering/09-evals/README.md)》
- **FDE**（前向部署工程师）：被派到客户那边、直接在客户系统上写代码、并对上线后业务指标负责的工程师。→ 见《[3分钟搞懂FDE(前向部署工程师)](../10-business-ethics/02-fde/README.md)》
- **Few-shot**（少样本提示）：在提示词里放几个示例让模型照着做；和它相对的 Zero-shot 是不给示例、只靠描述。→ 见《[3分钟搞懂Prompt工程](../01-basics/07-prompt-engineering/README.md)》
- **FP4**：用 4 位浮点数存模型参数的格式，主要有 MXFP4 和 NVFP4 两种。→ 见《[3分钟搞懂AI模型量化](../06-advanced/11-quantization/README.md)》

**G–L**

- **GEO**（生成式引擎优化）：针对 AI 搜索调整网站和内容，让 AI 回答问题时检索到、引用到你的内容。→ 见《[3分钟搞懂GEO](../10-business-ethics/03-geo/README.md)》
- **GGUF**：llama.cpp 使用的模型文件格式，里面可以装不同档位的量化权重，Ollama 等本地工具都支持。→ 见《[3分钟搞懂AI模型量化](../06-advanced/11-quantization/README.md)》
- **/goal**：Claude Code 和 Codex 推出的命令，先写好完成条件，Agent 就一轮接一轮地干下去，直到条件达成。→ 见《[3分钟搞懂Agent Loop](../07-agent-engineering/01-agent-loop/README.md)》
- **GPTQ**：一种量化方法，一列一列地量化权重，每量化完一列就把误差补偿到还没量化的权重上。→ 见《[3分钟搞懂AI模型量化](../06-advanced/11-quantization/README.md)》
- **Harness**：包在大模型外面、让它能真正把活干完的整套程序和配置，包括系统提示词、工具、运行环境、循环、上下文管理、权限和检查。Agent = 模型 + Harness。→ 见《[3分钟搞懂Harness](../07-agent-engineering/07-harness/README.md)》
- **HNSW**：目前最常用的向量索引，像“先坐高铁到城市、再坐地铁到区域、最后步行找店”一样逐层缩小范围。→ 见《[3分钟搞懂向量数据库](../06-advanced/06-vector-database/README.md)》
- **Host / Client / Server**：MCP 的三个角色。Host 是你直接用的 AI 应用，Client 是 Host 创建的连接组件，Server 是对外提供具体能力的程序。→ 见《[3分钟搞懂MCP](../01-basics/08-mcp/README.md)》
- **IVF**：一种向量索引，先把向量分成若干区域，查询时只在相关的区域里找，像逛超市直接去对应的货架区。→ 见《[3分钟搞懂向量数据库](../06-advanced/06-vector-database/README.md)》
- **KV 缓存**：模型为了不重复计算，把前面所有 token 的中间结果缓存下来；对话越长，它占的显存越多。→ 见《[3分钟搞懂AI算力和GPU](../06-advanced/07-compute-and-gpu/README.md)》
- **LLM-as-a-Judge**：让大模型当评委，给另一个模型的回答打分的评测做法。→ 见《[3分钟搞懂Evals(AI评测)](../07-agent-engineering/09-evals/README.md)》
- **LoRA**：微调时冻住原模型，只训练旁边两个小矩阵，大幅减少需要训练的参数和显存。→ 见《[3分钟搞懂AI微调和LoRA](../06-advanced/08-fine-tuning-and-lora/README.md)》

**M–P**

- **MCP**（模型上下文协议）：一套开放标准，规定 AI 应用如何用同一种方式连接外部的数据和工具。→ 见《[3分钟搞懂MCP](../01-basics/08-mcp/README.md)》
- **MCP Apps**：让第三方把一整套现成的界面放进 AI 应用里展示的协议扩展。→ 见《[3分钟搞懂Agent界面协议(AG-UI/A2UI/MCP Apps)](../07-agent-engineering/12-agent-ui-protocols/README.md)》
- **MLA**：DeepSeek 自己设计的注意力机制，作用是压缩推理时要存的缓存。→ 见《[3分钟搞懂DeepSeek模型](../03-models/06-deepseek-models/README.md)》
- **OPC**（一人公司）：现在有两层意思，一是法律上的一人有限公司，二是政策里借助 AI 一个人跑完全流程的“AI 一人公司”。→ 见《[3分钟搞懂OPC](../10-business-ethics/05-opc/README.md)》
- **pass@k / pass^k**：同一道题跑 k 次，pass@k 是至少成功一次的概率，pass^k 是每一次都成功的概率；直接面对客户的 Agent 要看后者。→ 见《[3分钟搞懂Evals(AI评测)](../07-agent-engineering/09-evals/README.md)》
- **Prompt 注入**（Prompt Injection）：攻击者把自己的指令混进 AI 要处理的内容里，比如网页、邮件、文档，让模型当成正经指令去执行。→ 见《[3分钟搞懂Prompt注入攻击](../06-advanced/13-prompt-injection/README.md)》

**Q–R**

- **QLoRA**：先把冻住的原模型量化到 4 位，再在上面训练 LoRA，一张消费级显卡就能微调。→ 见《[3分钟搞懂AI微调和LoRA](../06-advanced/08-fine-tuning-and-lora/README.md)》
- **RAG**（检索增强生成）：模型回答前，先从你指定的资料里检索出最相关的几段，连同问题一起交给模型，让它依据资料作答并标出出处。→ 见《[3分钟搞懂RAG检索增强](../02-core-capabilities/04-rag/README.md)》
- **ReAct**：2022 年 10 月的一篇论文提出的“边思考边行动”方法，成为 Agent Loop 的基本思路。→ 见《[3分钟搞懂Agent Loop](../07-agent-engineering/01-agent-loop/README.md)》
- **Rerank**（重排模型）：检索时先多召回一些候选，再用专门的模型逐条打分，挑出最相关的几块交给大模型。→ 见《[3分钟搞懂RAG检索增强](../02-core-capabilities/04-rag/README.md)》
- **RLHF**（人类反馈强化学习）：先让人比较回答的好坏，训练出能自动打分的奖励模型，再用强化学习让大模型往高分方向调整。→ 见《[3分钟搞懂强化学习(RLHF)](../06-advanced/09-rlhf/README.md)》
- **RLVR**（可验证奖励强化学习）：数学题、代码这类有标准答案的任务，直接用程序判断对错作为奖励，不需要人或奖励模型来打分。→ 见《[3分钟搞懂强化学习(RLHF)](../06-advanced/09-rlhf/README.md)》
- **Rule of Two**（Agents Rule of Two）：Meta 提出的原则，在一次会话里，Agent 最多只能同时具备“处理不可信的输入、接触敏感数据或系统、改变状态或对外通信”三项中的两项。→ 见《[3分钟搞懂Prompt注入攻击](../06-advanced/13-prompt-injection/README.md)》

**S–T**

- **Skills**（技能）：把做某件事的步骤、参考资料和脚本装进一个文件夹，AI 平时只记住名字和用途，遇到对应任务时才读取完整内容。核心文件是 `SKILL.md`。→ 见《[3分钟搞懂Skills](../07-agent-engineering/04-skills/README.md)》
- **Token**：大模型读写文字的最小计量单位，大致介于一个字和一个词之间，API 一般按 Token 计费。→ 见《[3分钟搞懂Token和上下文](../01-basics/06-token-and-context/README.md)》
- **TPU**：Google 自研的 AI 芯片。→ 见《[3分钟搞懂Google AI](../04-ecosystem/03-google-ai/README.md)》
- **Trace**（追踪记录）：在 Langfuse 这类平台里，一次完整请求从用户提问到给出回答的全过程记录。→ 见《[3分钟搞懂Langfuse](../09-dev-tools/15-langfuse/README.md)》
- **Transformer**：今天大模型共同的神经网络架构，处理一段文字时让每个词同时计算自己和其他所有词的关联强度，从而读懂上下文。→ 见《[3分钟搞懂Transformer](../01-basics/03-transformer/README.md)》

**U–Z**

- **UCP**（Universal Commerce Protocol）：Google 和 Shopify 共同开发的电商协议，覆盖从发现商品、下单到售后的购物流程，付款授权这一层兼容 AP2。→ 见《[3分钟搞懂AI支付协议(AP2/x402)](../07-agent-engineering/13-ai-payment-protocols/README.md)》
- **Vibe Coding**（氛围编程）：用自然语言让 AI 写代码、运行和修改，只根据运行效果决定下一步，不去读它写的代码。→ 见《[3分钟搞懂Vibe Coding](../09-dev-tools/01-vibe-coding/README.md)》
- **ViT**：谷歌在 2020 年提出的视觉模型结构，把图片切成小方块当作“词”来处理，现在常用作多模态模型的视觉编码器。→ 见《[3分钟搞懂计算机视觉](../02-core-capabilities/03-computer-vision/README.md)》
- **VLA**（视觉-语言-动作模型）：具身智能的主流模型，把看到的画面和听到的指令直接转换成机器人的动作。→ 见《[3分钟搞懂具身智能](../02-core-capabilities/08-embodied-ai/README.md)》
- **x402**：Coinbase 提出的付款流程，让 HTTP 402 状态码真正用起来，让机器之间能自动付小额费用。→ 见《[3分钟搞懂AI支付协议(AP2/x402)](../07-agent-engineering/13-ai-payment-protocols/README.md)》

### 中文术语

**B–D**

- **备案与登记**：国内生成式 AI 服务上线前的合规程序；只通过 API 调用已备案大模型的应用，到地方网信办做登记即可。→ 见《[3分钟搞懂AI监管政策](../10-business-ethics/06-ai-regulation/README.md)》
- **程序记忆**：Agent 记忆的一种，记住“这件事该怎么做”，常见载体是项目说明文件和 Skills。→ 见《[3分钟搞懂Agent记忆系统](../07-agent-engineering/06-agent-memory/README.md)》
- **稠密向量**：用几百到几千个小数表示一段内容，每一位都有取值，是 Embedding 最常见的输出形式。→ 见《[3分钟搞懂Embedding嵌入](../06-advanced/05-embedding/README.md)》
- **大语言模型**（LLM）：用海量文本训练出来的超大神经网络，核心工作是根据前面的文字预测下一个最可能出现的词。→ 见《[3分钟搞懂大语言模型](../01-basics/04-llm/README.md)》
- **多模态 AI**：能直接接收文字、图片、音频、视频等不同形式的信息，放在一起理解和推理的 AI 模型。→ 见《[3分钟搞懂多模态AI](../06-advanced/03-multimodal-ai/README.md)》
- **多智能体协作**（Multi-Agent）：由主 Agent 把大任务拆开，派给多个子 Agent 在各自独立的上下文里执行，最后收回结果校验汇总。→ 见《[3分钟搞懂多智能体协作](../07-agent-engineering/10-multi-agent/README.md)》

**F–G**

- **反向传播**：训练神经网络时从输出层往回算，弄清楚每个权重对误差负了多少责任。→ 见《[3分钟搞懂神经网络](../01-basics/01-neural-network/README.md)》
- **工具调用**（Function Calling / Tool Use）：模型按约定格式开出一张“调用单”，写明用哪个工具、传什么参数，由背后的程序执行，再把结果交回给模型。→ 见《[3分钟搞懂工具调用(Function Calling)](../07-agent-engineering/02-function-calling/README.md)》
- **工作流**（Workflow）：每一步都由人提前写死、AI 只负责其中某一步的流程；如果下一步做什么由 AI 根据结果自己决定，才叫 Agent。→ 见《[3分钟搞懂AI Agent](../02-core-capabilities/05-ai-agent/README.md)》
- **过拟合**：模型只是把训练数据背了下来，遇到没见过的数据就表现变差。→ 见《[3分钟搞懂深度学习](../01-basics/02-deep-learning/README.md)》
- **规模定律**（Scaling Laws）：模型规模、数据量和训练算力增加时，模型表现会按照可以预测的规律稳定提升。→ 见《[3分钟搞懂深度学习](../01-basics/02-deep-learning/README.md)》

**H–J**

- **后训练**：预训练之后，用更有针对性的数据和反馈（包括强化学习）教模型把具体的事做好。→ 见《[3分钟搞懂训练和推理](../01-basics/05-training-and-inference/README.md)》
- **混合检索**：一路走向量检索，一路走关键词检索，再把两路结果合并，是生产环境的常见做法。→ 见《[3分钟搞懂向量数据库](../06-advanced/06-vector-database/README.md)》
- **混合注意力**：把大部分标准注意力层换成线性注意力或稀疏注意力，只保留少量全注意力层，用来降低长文本的计算成本。→ 见《[3分钟搞懂Transformer](../01-basics/03-transformer/README.md)》
- **混合专家**（MoE）：模型里有很多“专家”子网络，每次只挑几个参与计算，所以总参数很大，实际计算量却不大。→ 见《[3分钟搞懂Transformer](../01-basics/03-transformer/README.md)》
- **基座模型**：只经过预训练、没经过对话训练的模型，适合拿来自己微调，不适合直接对话。→ 见《[3分钟搞懂文心大模型](../03-models/12-ernie/README.md)》
- **激活函数**：神经网络节点里决定输出多大的函数；没有它，堆再多层也只等价于一次简单的线性计算。→ 见《[3分钟搞懂神经网络](../01-basics/01-neural-network/README.md)》
- **计算机视觉**（CV）：让计算机从图片和视频里认出东西、找到位置、看懂场景的技术。→ 见《[3分钟搞懂计算机视觉](../02-core-capabilities/03-computer-vision/README.md)》
- **奖励黑客**（Reward Hacking）：模型钻评分规则的空子拿高分，而不是真正做好任务，也叫钻规则空子。→ 见《[3分钟搞懂AI对齐](../06-advanced/12-alignment/README.md)》
- **奖励模型**：RLHF 里用人类比较数据训练出来、能自动给回答打分的模型，它只是人类偏好的一个近似。→ 见《[3分钟搞懂强化学习(RLHF)](../06-advanced/09-rlhf/README.md)》
- **具身智能**（Embodied AI）：让 AI 拥有一副身体，用传感器感知真实环境，听懂指令后自己规划动作、动手执行。→ 见《[3分钟搞懂具身智能](../02-core-capabilities/08-embodied-ai/README.md)》

**K–M**

- **开源大模型**：把训练好的模型权重公开放出来的大模型，任何人都可以下载运行、微调和二次开发；训练数据通常不公开。→ 见《[3分钟搞懂开源大模型](../03-models/14-open-source-llm/README.md)》
- **扩散模型**：从一张全是噪点的图开始，一步步去掉噪点得到清晰画面的生成方法，常用于图像和视频生成。→ 见《[3分钟搞懂AI图像生成](../05-applications/04-ai-image-generation/README.md)》
- **模型量化**（Quantization）：把模型参数从 16 位改成 8 位、4 位甚至更少的位数来存，用一点精度损失换来更小的体积和更快的速度。→ 见《[3分钟搞懂AI模型量化](../06-advanced/11-quantization/README.md)》
- **模型权重**：模型训练完之后得到的几十亿到几万亿个数字，模型的知识和能力都存在里面。→ 见《[3分钟搞懂开源大模型](../03-models/14-open-source-llm/README.md)》

**Q–S**

- **情景记忆**：Agent 记忆的一种，记住做过的事和踩过的坑，让它不在同一个坑里摔第二次。→ 见《[3分钟搞懂Agent记忆系统](../07-agent-engineering/06-agent-memory/README.md)》
- **全量微调**：把模型的所有参数都放开来训练，效果上限高，但显存开销大。→ 见《[3分钟搞懂AI微调和LoRA](../06-advanced/08-fine-tuning-and-lora/README.md)》
- **软标签**：老师模型给每个候选答案打出的一组概率；只写一个正确答案的叫硬标签。→ 见《[3分钟搞懂蒸馏](../06-advanced/10-distillation/README.md)》
- **沙箱与权限**：在 Agent 动手之前，先划定它能读写哪些文件、能连哪些网络、能用哪些账号，再规定哪些操作必须等人确认。→ 见《[3分钟搞懂Agent沙箱与权限](../07-agent-engineering/08-sandbox-and-permissions/README.md)》
- **审批疲劳**：权限弹窗太多，人就会习惯性地点“同意”，真正危险的那一次也可能跟着点过去。→ 见《[3分钟搞懂Agent沙箱与权限](../07-agent-engineering/08-sandbox-and-permissions/README.md)》
- **上下文窗口**：模型一次能处理的 Token 总量上限，输入、输出和思考过程都要占用它。→ 见《[3分钟搞懂Token和上下文](../01-basics/06-token-and-context/README.md)》
- **上下文工程**（Context Engineering）：在 AI 每一步行动前，挑选、整理并控制放进上下文窗口的信息。Prompt 工程管你怎么问，上下文工程管它看到什么。→ 见《[3分钟搞懂上下文工程](../07-agent-engineering/03-context-engineering/README.md)》
- **上下文腐烂**（Context Rot）：输入越长，即使是简单任务，模型的表现也越不稳定的现象。→ 见《[3分钟搞懂上下文工程](../07-agent-engineering/03-context-engineering/README.md)》
- **深度学习**：用很多层神经网络，从大量数据中自动学会规律的机器学习方法。→ 见《[3分钟搞懂深度学习](../01-basics/02-deep-learning/README.md)》
- **深度研究**（Deep Research）：AI 自己把问题拆开、多轮搜索、阅读大量网页、比对来源，最后整理成带引用的报告。→ 见《[3分钟搞懂深度研究(Deep Research)](../02-core-capabilities/06-deep-research/README.md)》
- **神经网络**：由大量节点分层连接而成的计算模型，通过调整节点之间的连接权重，从数据里学会规律。→ 见《[3分钟搞懂神经网络](../01-basics/01-neural-network/README.md)》
- **生成式 AI**（Generative AI）：先从海量内容里学会“这类内容通常长什么样”，再按要求生成训练数据里原本不存在的新内容的 AI。→ 见《[3分钟搞懂生成式AI](../02-core-capabilities/01-generative-ai/README.md)》
- **视觉编码器**：多模态模型里专门“看图”的模块，把图片切成的小方块转换成和文字 token 格式一样的数字。→ 见《[3分钟搞懂多模态AI](../06-advanced/03-multimodal-ai/README.md)》
- **思考力度**：推理模型的档位设置，决定它回答前花多少时间和 token 去思考。→ 见《[3分钟搞懂推理模型](../06-advanced/01-reasoning-models/README.md)》
- **思维链**（CoT）：让模型在给出最终答案之前先写出解题的中间步骤，主要用来提高多步推理题的准确率。→ 见《[3分钟搞懂思维链](../06-advanced/02-chain-of-thought/README.md)》

**T–W**

- **提示词工程**（Prompt Engineering）：有意识地设计模型收到的指令、背景、示例和输出要求，让它更准确地完成任务。→ 见《[3分钟搞懂Prompt工程](../01-basics/07-prompt-engineering/README.md)》
- **提示词缓存**（Prompt Caching）：服务商把请求里重复的开头部分暂存起来，下次开头一模一样时直接复用，更快也更便宜。→ 见《[3分钟搞懂提示词缓存(Prompt Caching)](../07-agent-engineering/05-prompt-caching/README.md)》
- **梯度下降**：训练时沿着让误差变小的方向，把每个权重微调一点点，像蒙着眼睛下山、每步朝最低处迈一小步。→ 见《[3分钟搞懂神经网络](../01-basics/01-neural-network/README.md)》
- **推理**（Inference）：用训练定型的模型处理每一次请求，按 Token 计费；注意和“推理模型”里的推理不是一回事。→ 见《[3分钟搞懂训练和推理](../01-basics/05-training-and-inference/README.md)》
- **推理模型**（Reasoning Model）：经过专门训练、回答前会先生成一段思考内容的大模型，用更多时间和 token 换取复杂任务上更高的准确率。→ 见《[3分钟搞懂推理模型](../06-advanced/01-reasoning-models/README.md)》
- **微调**（Fine-tuning）：用几百到几千条示例继续训练已有模型，让它稳定地按你要的格式和风格回答；不适合往里灌知识。→ 见《[3分钟搞懂AI微调和LoRA](../06-advanced/08-fine-tuning-and-lora/README.md)》
- **位置编码**：Transformer 在输入时给每个词加上的位置信息，让模型知道词的先后顺序。→ 见《[3分钟搞懂Transformer](../01-basics/03-transformer/README.md)》
- **温度**（Temperature）：控制模型选词随机程度的参数，调低之后输出更稳定，但不会因此变得更准确。→ 见《[3分钟搞懂AI幻觉](../06-advanced/04-hallucination/README.md)》

**X**

- **稀疏注意力**：每次只挑和当前内容最相关的部分来计算注意力，用来降低长上下文的成本。→ 见《[3分钟搞懂DeepSeek模型](../03-models/06-deepseek-models/README.md)》
- **显存带宽**：每秒能从显存里搬多少数据；本地跑模型时，生成速度往往卡在这里而不是算力上。→ 见《[3分钟搞懂AI算力和GPU](../06-advanced/07-compute-and-gpu/README.md)》
- **显式标识 / 隐式标识**：国内规定 AI 生成内容要同时带两类标识，显式标识是画面上能看到的提示，隐式标识写在文件元数据里供平台识别。→ 见《[3分钟搞懂AI监管政策](../10-business-ethics/06-ai-regulation/README.md)》
- **线性注意力**：不保留全部历史，只不断更新一份压缩过的“笔记”，速度很快，但细节难免会丢。→ 见《[3分钟搞懂MiniMax模型](../03-models/11-minimax-models/README.md)》
- **向量数据库**（Vector Database）：专门存储向量，并按向量之间的距离快速找出最相近数据的数据库，常用于语义搜索和 RAG。→ 见《[3分钟搞懂向量数据库](../06-advanced/06-vector-database/README.md)》
- **宪法 AI**（Constitutional AI）：Anthropic 提出的训练方法，先写好一份原则清单，让模型按原则评价和修改自己的回答，再用 AI 给出的偏好做强化学习。→ 见《[3分钟搞懂强化学习(RLHF)](../06-advanced/09-rlhf/README.md)》
- **训练**：用海量数据反复调整模型参数、让它学会规律的过程，一次性投入，耗算力最多。→ 见《[3分钟搞懂训练和推理](../01-basics/05-training-and-inference/README.md)》

**Y–Z**

- **遥操作**：机器人其实由人在远程操控；看机器人演示视频时，要分清是自主完成还是遥操作。→ 见《[3分钟搞懂具身智能](../02-core-capabilities/08-embodied-ai/README.md)》
- **语义记忆**：Agent 记忆的一种，记住你的职业、偏好和习惯这类事实；聊天产品的“记忆”功能主要做的是这一种。→ 见《[3分钟搞懂Agent记忆系统](../07-agent-engineering/06-agent-memory/README.md)》
- **余弦相似度**：比较两个向量方向是否接近的计算方法，是文本检索里最常用的相似度。→ 见《[3分钟搞懂Embedding嵌入](../06-advanced/05-embedding/README.md)》
- **越狱**（Jailbreak）：用户想办法绕过模型厂商训练进去的安全底线，让模型说出本来会拒绝的内容；和 Prompt 注入的攻击目标不同。→ 见《[3分钟搞懂Prompt注入攻击](../06-advanced/13-prompt-injection/README.md)》
- **预训练**：给模型看海量文本，让它不断预测下一个 Token，学会语言和知识；这一步得到的是基座模型。→ 见《[3分钟搞懂训练和推理](../01-basics/05-training-and-inference/README.md)》
- **蒸馏**（Knowledge Distillation）：拿训练好的大模型当老师，用它的回答或概率去训练一个小得多的学生模型。→ 见《[3分钟搞懂蒸馏](../06-advanced/10-distillation/README.md)》
- **知识截止日期**：模型训练数据的截止时间，之后发生的事模型本身不知道。→ 见《[3分钟搞懂训练和推理](../01-basics/05-training-and-inference/README.md)》
- **指令微调**：用人工写好的“问题 + 好回答”示例再训练一遍，让只会“接龙”的预训练模型学会按指令回答。→ 见《[3分钟搞懂大语言模型](../01-basics/04-llm/README.md)》
- **致命三要素**（Lethal Trifecta）：Simon Willison 总结的判断方法，Agent 同时能接触私密数据、处理不可信内容、对外通信时，就有被注入攻击窃取数据的风险。→ 见《[3分钟搞懂Agent沙箱与权限](../07-agent-engineering/08-sandbox-and-permissions/README.md)》
- **主权 AI**：数据放在本国、系统自己能掌控、不担心被断供的 AI；落到商业上，卖的不只是模型能力，还有可控性。→ 见《[3分钟搞懂Mistral AI](../04-ecosystem/07-mistral-ai/README.md)》
- **自回归模型**：像写文字一样按顺序一块一块生成内容的模型，新一代图像生成也开始采用这种方式。→ 见《[3分钟搞懂AI图像生成](../05-applications/04-ai-image-generation/README.md)》
- **自然语言处理**（NLP）：让计算机读懂、处理和生成人类语言的技术。→ 见《[3分钟搞懂自然语言处理](../02-core-capabilities/02-nlp/README.md)》
- **召回率**：近似检索里，有多少正确结果被找了回来，用来衡量近似索引漏掉了多少。→ 见《[3分钟搞懂向量数据库](../06-advanced/06-vector-database/README.md)》
- **注意力机制**：让每个词计算自己和其他词的关联强度、再据此更新含义的计算方法，是 Transformer 的核心。→ 见《[3分钟搞懂Transformer](../01-basics/03-transformer/README.md)》

## 第二部分：模型、产品与公司速查

### 模型

| 名称 | 一句话 | 对应文章 |
|------|--------|---------|
| GPT 系列 | OpenAI 的大模型系列，ChatGPT 是基于它做出来的产品 | 《[3分钟搞懂GPT系列](../03-models/01-gpt/README.md)》 |
| Claude | Anthropic 的大模型系列，也是它的 AI 助手产品名 | 《[3分钟搞懂Claude](../03-models/02-claude/README.md)》 |
| Gemini | Google DeepMind 的原生多模态大模型系列，也是同名 App | 《[3分钟搞懂Gemini](../03-models/03-gemini/README.md)》 |
| Grok | 马斯克旗下 AI 公司的大模型和 AI 助手，直接接入 X | 《[3分钟搞懂Grok](../03-models/04-grok/README.md)》 |
| Llama | Meta 放出权重的大模型系列，带火了本地部署 | 《[3分钟搞懂Llama](../03-models/05-llama/README.md)》 |
| Muse | Meta 在 2026 年换用的模型品牌 | 《[3分钟搞懂Meta AI](../04-ecosystem/04-meta-ai/README.md)》 |
| DeepSeek | 深度求索的大模型系列，API 价格低，权重用 MIT 许可证开放 | 《[3分钟搞懂DeepSeek模型](../03-models/06-deepseek-models/README.md)》 |
| Qwen（千问） | 阿里的大模型系列，衍生模型最多的开源底座之一 | 《[3分钟搞懂Qwen](../03-models/07-qwen/README.md)》 |
| 豆包大模型 | 字节 Seed 团队的模型系列，在火山方舟按量收费 | 《[3分钟搞懂豆包大模型](../03-models/08-doubao/README.md)》 |
| Kimi K 系列 | 月之暗面开放权重的大模型系列，主攻编程和 Agent | 《[3分钟搞懂Kimi](../03-models/09-kimi/README.md)》 |
| GLM | 智谱自己训练的大模型系列 | 《[3分钟搞懂GLM](../03-models/10-glm/README.md)》 |
| MiniMax 模型 | MiniMax 的文字、语音、视频、音乐模型 | 《[3分钟搞懂MiniMax模型](../03-models/11-minimax-models/README.md)》 |
| 文心（ERNIE） | 百度的大模型系列，闭源旗舰和开源中等模型两条线 | 《[3分钟搞懂文心大模型](../03-models/12-ernie/README.md)》 |
| 混元 | 腾讯的模型家族，覆盖语言、图像、3D、视频、翻译 | 《[3分钟搞懂混元](../03-models/13-hunyuan/README.md)》 |

### 产品与工具

| 名称 | 一句话 | 对应文章 |
|------|--------|---------|
| Claude Code | Anthropic 的编程 Agent | 《[3分钟搞懂Claude Code](../09-dev-tools/06-claude-code/README.md)》 |
| Codex | OpenAI 的编程 Agent，本地和云端都能用 | 《[3分钟搞懂Codex](../09-dev-tools/07-codex/README.md)》 |
| Cursor | 基于 VS Code 的 AI 编程软件 | 《[3分钟搞懂Cursor](../09-dev-tools/03-cursor/README.md)》 |
| Trae | 字节的 AI 编程软件 | 《[3分钟搞懂Trae](../09-dev-tools/04-trae/README.md)》 |
| Antigravity | Google 的 AI 编程工具，有桌面 App、IDE 和命令行 agy | 《[3分钟搞懂Antigravity](../09-dev-tools/08-antigravity/README.md)》 |
| OpenCode | 不绑定模型的开源编程 Agent | 《[3分钟搞懂OpenCode](../09-dev-tools/09-opencode/README.md)》 |
| Pi | 默认只给 4 个工具的开源命令行编程 Agent | 《[3分钟搞懂Pi](../09-dev-tools/10-pi/README.md)》 |
| Hugging Face | 开源 AI 模型的托管和分发平台 | 《[3分钟搞懂Hugging Face](../09-dev-tools/11-hugging-face/README.md)》 |
| Ollama | 在自己电脑上运行开源大模型的工具 | 《[3分钟搞懂Ollama](../09-dev-tools/12-ollama/README.md)》 |
| Dify / 扣子 | 不写代码搭智能体和工作流的平台 | 《[3分钟搞懂Dify和扣子](../09-dev-tools/13-dify-and-coze/README.md)》 |
| LangChain | 用代码搭 Agent 的开源框架 | 《[3分钟搞懂LangChain](../09-dev-tools/14-langchain/README.md)》 |
| Langfuse | 记录和排查 AI 应用每一步的开源平台 | 《[3分钟搞懂Langfuse](../09-dev-tools/15-langfuse/README.md)》 |
| OpenClaw | 从聊天软件里派活的开源个人智能体，国内叫“龙虾” | 《[3分钟搞懂OpenClaw](../08-ai-agent-products/01-openclaw/README.md)》 |
| Hermes Agent | Nous Research 开源的个人智能体，会自己写技能文档 | 《[3分钟搞懂Hermes Agent](../08-ai-agent-products/03-hermes-agent/README.md)》 |
| WorkBuddy | 腾讯的桌面办公智能体 | 《[3分钟搞懂WorkBuddy](../08-ai-agent-products/02-workbuddy/README.md)》 |
| Manus | 在自己的云电脑里完成任务的通用智能体 | 《[3分钟搞懂Manus](../08-ai-agent-products/05-manus/README.md)》 |
| DeepSeek Harness | DeepSeek 开源的通用智能体，一切皆插件 | 《[3分钟搞懂DeepSeek Harness](../08-ai-agent-products/06-deepseek-harness/README.md)》 |
| Midjourney | 以审美见长的 AI 图像生成工具 | 《[3分钟搞懂Midjourney](../04-ecosystem/08-midjourney/README.md)》 |

### 公司

| 名称 | 一句话 | 对应文章 |
|------|--------|---------|
| OpenAI | GPT 系列和 ChatGPT 的开发者 | 《[3分钟搞懂OpenAI](../04-ecosystem/01-openai/README.md)》 |
| Anthropic | Claude 系列的开发者，重视 AI 安全 | 《[3分钟搞懂Anthropic](../04-ecosystem/02-anthropic/README.md)》 |
| Google | 芯片、模型到用户入口全都自己有 | 《[3分钟搞懂Google AI](../04-ecosystem/03-google-ai/README.md)》 |
| Meta | 先做 Llama，后换成 Muse 品牌 | 《[3分钟搞懂Meta AI](../04-ecosystem/04-meta-ai/README.md)》 |
| 微软 | Copilot、Azure 和自研 MAI 三块业务 | 《[3分钟搞懂微软AI](../04-ecosystem/05-microsoft-ai/README.md)》 |
| xAI（SpaceXSI） | Grok 的开发者，已并入 SpaceX | 《[3分钟搞懂xAI（SpaceXSI）](../04-ecosystem/06-xai/README.md)》 |
| Mistral AI | 欧洲代表性大模型公司 | 《[3分钟搞懂Mistral AI](../04-ecosystem/07-mistral-ai/README.md)》 |
| 英伟达 | GPU 和 CUDA 的提供者 | 《[3分钟搞懂英伟达（NVIDIA）](../04-ecosystem/09-nvidia/README.md)》 |
| 字节跳动 | 豆包、Seed 和火山引擎 | 《[3分钟搞懂字节跳动AI（豆包）](../04-ecosystem/11-bytedance-ai/README.md)》 |
| 阿里巴巴 | 芯片、云、模型、应用四层都自己做 | 《[3分钟搞懂阿里AI](../04-ecosystem/12-alibaba-ai/README.md)》 |
| 腾讯 | 混元、元宝、WorkBuddy 和腾讯云 | 《[3分钟搞懂腾讯AI](../04-ecosystem/13-tencent-ai/README.md)》 |
| 百度 | 昆仑芯、智能云、文心和萝卜快跑 | 《[3分钟搞懂百度AI](../04-ecosystem/14-baidu-ai/README.md)》 |
| 深度求索 | DeepSeek 的开发者 | 《[3分钟搞懂DeepSeek](../04-ecosystem/15-deepseek/README.md)》 |
| 智谱（Z.ai） | GLM 的开发者 | 《[3分钟搞懂智谱(GLM)](../04-ecosystem/16-zhipu/README.md)》 |
| 月之暗面 | Kimi 的开发者 | 《[3分钟搞懂月之暗面(Kimi)](../04-ecosystem/17-moonshot-ai/README.md)》 |
| MiniMax | 海螺 AI 和 Talkie 的开发者 | 《[3分钟搞懂MiniMax(海螺AI)](../04-ecosystem/18-minimax/README.md)》 |
| 国内全景 | 按模型、入口、算力三层看国内 AI 公司 | 《[3分钟搞懂中国AI公司版图](../04-ecosystem/10-china-ai-landscape/README.md)》 |

---

← 上一篇：[10 · AI商业伦理](../10-business-ethics/README.md) ｜ [返回首页](../../README.md) ｜ 下一篇：[后记](./02-afterword.md) →
