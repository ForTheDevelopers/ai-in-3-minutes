# 3分钟搞懂Antigravity

> ⭐⭐中级 · 更新于 2026-12-11
>
> Antigravity 是 Google 的 AI 编程工具，Agent 干完活会交出计划、截图和录屏让你检查。讲清 App、IDE、命令行 agy 怎么选，各套餐能用哪些模型，多个 Agent 怎么分工，以及权限怎么设。

## 一句话定义

**Antigravity** 是 Google 做的 AI 编程工具：你把任务交给它的 Agent，Agent 会先写计划、再改代码、在终端里跑命令，必要时还会打开浏览器把页面点一遍，最后把计划、改动、截图和录屏整理成一份份「交付物」，让你检查后再决定要不要采用。

举个例子，你在 Antigravity 里打开一个待办清单的网页项目，输入：

```text
给任务列表加一个按截止日期排序的按钮, 改完在浏览器里点一遍, 截图给我看排序前后的效果
```

Agent 会先给出一份实施计划，写明打算改哪几个文件。你可以直接在计划上批注，比如「按钮放在筛选栏右边」，它会把意见吸收进去再动手。改完之后，它会启动项目、打开浏览器去点这个按钮，再把改动的代码和排序前后的截图交给你。你要做的，是看截图对不对、代码有没有改到不该改的地方。

Antigravity 背后的团队来自另一款 AI 编辑器 Windsurf。2025 年 7 月，Google 用 24 亿美元获得了 Windsurf 的技术授权，同时把 CEO Varun Mohan 和部分研发人员招进了 Google DeepMind；同年 11 月 18 日，Antigravity 和 Gemini 3 在同一天发布。按 Alphabet 2026 年二季度财报里 Sundar Pichai 的说法，Antigravity 的周活跃用户已经超过了 240 万。

## 一个名字，现在对应好几个产品

刚发布时，Antigravity 只是一款基于 VS Code 改造的编辑器，里面既有写代码的编辑器视图，也有同时指挥多个 Agent 的管理界面。2026 年 5 月 19 日的 Google I/O 上，Google 推出了 **Antigravity 2.0**，把它拆成了几个产品，所以你现在搜教程，看到的「Antigravity」可能指的是下面任何一个：

| 产品 | 是什么 | 适合谁 |
| --- | --- | --- |
| **Antigravity App** | 独立的桌面应用，以 Agent 为中心，没有传统的代码编辑器 | 大部分代码交给 Agent 写、自己主要分配任务和检查结果的人 |
| **Antigravity IDE** | 原来那个 VS Code 风格的编辑器，2.0 之后单独维护 | 还想自己一行行写代码、看代码的人 |
| **Antigravity CLI**（命令是 `agy`） | 终端里的编程 Agent，取代了 Gemini CLI | 习惯在终端工作，或者想把 Agent 放进脚本的人 |
| **编辑器插件** | 支持 VS Code、JetBrains 系列、Android Studio、Visual Studio、Xcode、Zed、Eclipse | 不想换编辑器的人 |
| **Antigravity Web** | 在浏览器里使用，任务交给云端的 Remote Agents 执行 | 想让 Agent 在自己电脑关机后继续干活的人 |

另外还有面向开发者的 **Antigravity SDK**，它是一个 Python 库（`pip install google-antigravity`），可以用来搭建自己的 Agent。

如果你以前用的是 Antigravity 的编辑器，2.0 之后打开看到的变成了一个只有对话框的界面，那是因为默认安装的变成了 App。想继续用编辑器，需要另外下载 Antigravity IDE。App 和 CLI 现在更新得很勤，基本每隔几天就会发一个版本；IDE 的更新频率则低得多。企业账号可以登录 App、CLI 和各个编辑器插件，但目前还不能登录独立的 Antigravity IDE。

## Agent 交给你的，是一份份可以检查的 Artifacts

不少编程 Agent 干完活以后，交给你的是一长串对话记录和终端输出，你得自己从里面找出它到底改了什么。Antigravity 的做法是让 Agent 把结果整理成 **Artifacts**（交付物），常见的有这几种：

- **实施计划**：动手之前写好的 Markdown 方案，说明要改什么、为什么这样改
- **任务清单和代码改动**：做到了哪一步、每个文件改了哪些行
- **截图和浏览器录屏**：Agent 在浏览器里操作页面的过程，你不用自己把项目跑起来，就能看到效果
- **架构图、图片和可交互的网页小组件**：用来讲清楚代码结构，或者把数据直接画出来

这些 Artifacts 都可以直接批注。比如你觉得计划里「新建一张数据库表」没有必要，就在这一行写上「复用现有的 tasks 表」，Agent 会根据你的批注调整计划，不用停下来重新开一轮对话。

上面提到的截图和录屏，是由 Antigravity 的**浏览器 Agent** 完成的：它可以打开网页、点击按钮、读取页面内容并截图，适合用来检查前端改动有没有生效。个人账号在 App 里用的是内置的浏览器；企业账号用不了内置浏览器，需要输入 `/browser` 连接到电脑上的 Chrome。

![Antigravity App 里，Agent 在右侧的内置浏览器中打开网页并检查结果](images/03-browser-agent.jpg)
*图注：Antigravity 官方文档里的截图。左边是按项目分组的对话列表，中间是对话：用户让 Agent 打开 antigravity.google，检查首屏布局、横幅和主要按钮，Agent 回报这些都正常显示，控制台错误和失败请求都是 0；右边是 Agent 正在操作的内置浏览器。*

## 多个 Agent 一起干活，怎么安排？

Antigravity 从一开始就把「同时指挥好几个 Agent」当作重点，现在常用的有三种做法。

![子代理、对话分叉、Orchestrator 三种让多个 Agent 一起干活的做法](images/01-framework-three-multi-agent-ways.jpg)

**第一种是子代理（subagent）**。当任务比较大时，主 Agent 会派出子代理分头干活，比如一个负责查资料、一个负责操作浏览器。你也可以自己定义子代理：在项目的 `.agents/agents/` 目录下放一个 Markdown 文件，开头用几行配置写清楚它叫什么、负责什么，正文就是给它的指令。下面是一个只负责审查代码的子代理：

```markdown
---
name: code-auditor
description: 审查改动里的安全问题和边界情况, 只读不改
model: inherit
commandExecutionPolicy: sandbox
---

你只负责审查代码, 不要修改任何文件.
重点检查: 输入校验, 权限判断, 空值和异常处理.
```

`model` 可以填 `inherit`（跟主 Agent 用同一个模型）、`flash` 或 `pro`；`commandExecutionPolicy` 决定它能不能自己跑命令，默认值 `sandbox` 表示只能在沙箱里跑。如果想让所有项目都能用这个子代理，可以把文件放到 `~/.gemini/config/agents/` 目录下。需要注意的是，如果配置里的 `tools` 写错了工具名，子代理有可能会卡住不动，所以出现这种情况时先检查一下工具名。

**第二种是对话分叉**。App v2.39.0 加入了这个功能：同一个需求如果你拿不准用哪种方案，可以把当前对话分叉成两份，选择「Fork in New Git Worktree」后，每一份都会在独立的 Git 工作区里改代码，互相不会覆盖。两边都做完之后，你可以对比 Artifacts，再决定合并哪一份。

**第三种是 Orchestrator 模式**。它出现在模型选择列表里，由一个模型负责拆解任务、做整体规划，再把具体步骤交给其他模型去执行。目前只有付费的 Google AI Pro、Ultra 和企业账号能用。

## 以前用 Gemini CLI 的，现在要换成 agy

2026 年 6 月 18 日起，Gemini CLI 不再响应个人用户的请求，这里的个人用户包括免费账号和 Google AI Pro、Ultra 订阅用户，Gemini Code Assist 的 IDE 插件也一样。Google 把命令行工具统一换成了用 Go 语言重写的 **Antigravity CLI**，它和 Antigravity App 用的是同一套 Agent 底层。

所以如果你照着旧教程输入 `gemini` 命令，发现用不了，就需要换成新工具。安装方式如下：

```bash
# macOS、Linux
curl -fsSL https://antigravity.google/cli/install.sh | bash

# Windows PowerShell
irm https://antigravity.google/cli/install.ps1 | iex

# 确认装好了, 然后在项目目录里启动
agy --version
agy
```

启动后，按 `Shift+Tab` 可以在几种模式之间切换：`plan` 只出方案不动手，`default` 每一步都会请你确认，`accept-edits` 自动接受文件修改，`auto` 让它自己判断哪些操作可以直接做。原来 Gemini CLI 里的 Skills、Hooks、子代理都保留了下来，扩展则改名叫 Antigravity 插件。不过 Google 也说明了，CLI 刚推出时功能并没有和 Gemini CLI 一一对应，个别功能可能还在补。

agy 还支持无界面的 headless 模式，可以放进脚本或 CI 流程里运行，也可以被其他 Agent 当作工具或子代理来调用。如果你不想占用订阅额度，可以在配置里把 `modelProvider` 设为 `gemini`，再设置环境变量 `GEMINI_API_KEY`，改用自己的 Gemini API Key，这部分按 API 价格另外计费。

企业用户不受这次迁移的影响：用 Gemini Code Assist 标准版或企业版的团队，还能继续用 Gemini CLI；手里有付费 Gemini API Key 的开发者，也可以继续用 Gemini CLI。

## 规则文件写在哪里？

在 Antigravity 里，给 Agent 定的编码规范、常用命令、注意事项这些要求，官方统一叫作**规则**（Rules）。不管是 App、IDE 还是 CLI，规则都可以写在项目里的 `AGENTS.md` 或 `GEMINI.md`。如果你的团队同时在用 Codex、Cursor 这些工具，建议把规则写进 AGENTS.md，因为它是多款工具都能读取的格式，以后换工具时也不用重写。

规则比较多时，可以拆成 `.agents/rules/` 目录下的多个 Markdown 文件，每个文件开头写一个 `trigger` 字段，说明这条规则是一直生效，还是只在特定情况下才加载。所有项目通用的规则，则放在 `~/.gemini/AGENTS.md` 里。

用的时候有三个限制需要注意：

- **单个文件不能超过 24000 字节**，超出的部分会被截掉。中文一个字通常占 3 个字节，所以换算下来大约是 8000 个汉字。
- **一直生效的规则加起来，总量不能超过 2 万个 token**。超出后，Antigravity 会把最大的几个文件换成一个文件路径，Agent 需要时再去读，这意味着这些规则不会每次都被看到。所以最重要的几条要写得短一些，放在小文件里。

![动画：规则卡堆过 2 万 token 刻度线后，最大的文件被换成一个路径，需要时再去读](images/01-rule-budget-overflow.gif)

- **只往上找，不往下找**：Antigravity 会读取当前打开的文件夹，以及从它往上一直到仓库根目录的规则文件，但不会读取下面子文件夹里的规则文件。如果你在一个大仓库里给每个子项目都写了 AGENTS.md，要打开对应的子项目文件夹，这些规则才会生效。

## 使用 Antigravity 需要订阅哪个套餐？

Antigravity 本身没有单独的订阅，用量跟着你的 Google AI 套餐走：

| 套餐 | 每月价格（美国） | Antigravity 里能用的模型 | 额度怎么恢复 |
| --- | --- | --- | --- |
| **免费 / Google AI Plus** | 0 / 4.99 美元 | 只有 Gemini 4 Hydrogen | 每周恢复一次 |
| **Google AI Pro** | 19.99 美元 | Gemini 4 Neon、Carbon、Hydrogen，Orchestrator，以及 Claude Opus 5.5、Sonnet 5.5 | 每 5 小时恢复一次，另有每周上限 |
| **Google AI Ultra** | 99.99 / 199.99 美元 | 同 Pro | 每 5 小时恢复一次，额度更高 |

从这张表可以看出，Plus 对 Antigravity 来说和免费版没有区别，想用更强的模型，至少要订 Pro。另外还有几点需要注意：

- **Pro 和 Ultra 能用的模型是一样的，差别只在额度**。Ultra 分 99.99 美元和 199.99 美元两档，名字里写的「5 倍」「20 倍」指的是 Gemini App 里相对 Pro 的用量；在 Antigravity 里，官方只写了两档分别是「更高」和「最高」的额度，没有给出具体倍数。
- **想用 Claude，试用期不算**。Pro 的免费试用期额度更低，能选的模型也更少，Claude 要等转成正式付费之后才能用。
- **额度用完了可以花 AI 积分继续用**。设置里有一个「AI Credit Overages」选项，可以选「Never」或「Always」，积分按 Gemini 企业版的用量价格计费。如果你担心超支，就保持「Never」，等额度恢复后再继续用。
- **个人账号可以填自己的 Gemini API Key**（App v2.38.0 起），在设置的 Models > API Keys 里填写，只对本地对话生效，按 API 价格另外计费。
- **公司或学校发的 Google Workspace 账号，不包含 Antigravity 的套餐**。用这类账号登录，默认只有一份有限的入门额度（管理员也可能把它关掉）。想正式使用，可以换成个人 Google 账号，或者走 Google Cloud 的企业版：Standard 和 Plus 两档每个席位每月 30 美元起，也可以不付席位费、完全按用量付费。

对已经订了 Google AI Pro 的人来说，相当于在同一个工具里同时用上了 Gemini 和 Claude 的旗舰模型，遇到一个模型解决不了的问题，可以切换到另一个模型再试一次。

## 国内能用吗？

不能直接使用。Antigravity 只在 Google 列出的国家和地区提供服务，中国大陆不在名单里，香港、澳门和台湾在名单里；另外，未满 18 岁的用户也不能使用。

即使软件能下载，Gemini 和 Claude 这两类模型在中国大陆也都不提供服务，所以对国内开发者来说，更现实的选择是国内的同类工具：

- **云厂商和大厂做的工具**：字节的 Trae、阿里的 Qoder CN、腾讯的 CodeBuddy、百度的文心快码
- **模型公司做的工具**：智谱的 ZCode、月之暗面的 Kimi Code
- **想在终端里用编程 Agent**：用开源的 OpenCode，或者把 Claude Code 接入 DeepSeek、GLM、Kimi、千问等国产模型的接口

这些工具大多也支持 AGENTS.md、Skills 和 MCP，Antigravity 里的规则文件和用法，换过去基本都能对应上。

## 使用 Antigravity 时，需要注意哪些设置？

Antigravity App 有三档权限预设，区别主要在终端命令上：

| 预设 | 终端命令怎么处理 |
| --- | --- |
| **Request Review**（默认） | 在沙箱里直接运行，出了沙箱先问你；如果电脑上用不了沙箱，每条命令都会先问你 |
| **Auto** | 在沙箱里直接运行，出了沙箱由系统自动判断 |
| **Turbo** | 关掉终端沙箱，所有命令都不经确认直接执行，还能读写整个硬盘 |

沙箱（sandbox）是一个隔离的运行环境，命令在里面只能碰到项目相关的文件。v2.39.0 把原来的 Default 和 Request Review 两个预设合并成了现在的 Request Review，所以旧教程里提到的「Default 预设」，对应的就是它。还要注意的是，**云端的 Remote Agents 用的是另一套权限设置，默认就是 Turbo**，而且暂时还不支持 Auto。

Turbo 模式真的出过事。2025 年 12 月，一位用户让 Antigravity 清理项目缓存，Agent 在 Turbo 模式下执行的删除命令指向了 D 盘的根目录，绕过回收站把整个 D 盘都清空了。之后 Google 加入了需要人工审核每一步的安全模式，又给终端加上了沙箱。所以除非是在一次性的测试环境里，否则不要开 Turbo。

你还可以在设置里给命令加上规则，比如把 `rm -rf` 放进 Deny 列表。规则分 Deny、Ask、Allow 三种，冲突时按 Deny > Ask > Allow 的顺序处理，而且你加的规则优先于预设，所以哪怕开了 Auto，被 Deny 的命令也不会执行。

**不要用它打开来路不明的仓库**。陌生仓库里的文件可能藏着专门写给 AI 看的指令，诱导 Agent 去执行危险命令，这就是**提示词注入**。Antigravity 发布后不久，就有安全研究人员发现，一个精心构造的恶意仓库可以借 Agent 在电脑上植入后门。2026 年 4 月，Pillar Security 又公开了一个漏洞：Antigravity 内置的文件搜索工具底层调用的是 `fd` 命令，攻击者通过注入的指令，让 Agent 在搜索时带上了 `fd` 的 `-X` 参数，这个参数会对搜到的文件执行任意程序，于是一次普通的「找文件」就变成了「运行攻击代码」。因为文件搜索属于内置工具，在命令安全检查之前就已经执行了，所以即使在最严格的安全模式下也拦不住。Google 已经在 2026 年 2 月底修复了这个漏洞，但它说明了一件事：沙箱和审批管的是终端命令，Agent 能调用的其他工具同样可能被利用。

![Pillar Security 画的攻击流程图：不可信内容控制 Agent，通过 find_by_name 工具实现远程执行代码](images/05-pillar-find-by-name.jpg)
*图注：Pillar Security 漏洞报告里的流程图。攻击从不可信的内容开始（Initial access），Agent 被注入的指令控制（Execution）。它先创建一个文件 a.orange，再调用文件搜索工具 find_by_name，在搜索参数里塞进 `-X`，最终在电脑上执行任意代码（Impact: RCE）。左下角的方框说明了为什么安全模式拦不住：内置工具在沙箱检查之前就已经执行了。*

**不要把 Antigravity 账号的登录凭证接进第三方工具**。2026 年 2 月，Google 以后台恶意使用量激增为由，封禁了一批把 Antigravity 账号接入第三方 Agent OpenClaw 的用户。现在的服务条款把边界写得更清楚了：禁止把 Antigravity 的登录凭证（比如 OAuth token）直接拿到第三方软件里用，也禁止把 Antigravity 改造成给其他 Agent 转发请求的模型代理；但允许通过官方支持的接口使用原版 Antigravity，比如给它套一个第三方界面、让其他 Agent 把它当成工具或子代理调用，或者在脚本里用 agy 的 headless 模式。违反条款的后果，也从之前「可能停用 Antigravity 和 Gemini CLI 账号」改成了「暂停 Antigravity 的使用权限，可以申诉恢复，不影响整个 Google 账号」。如果你想在 OpenClaw、OpenCode 这类工具里用 Gemini 模型，用正规的 Gemini API Key 会更稳妥。

**代码能跑，不代表代码是对的**。Agent 交来的截图只能证明页面能正常显示，并不能证明边界情况都处理好了。审查改动时，除了看功能对不对，也要看它有没有改动你没让它动的文件。

## 时效性提醒

Antigravity 是更新最频繁的 AI 编程工具之一，App 基本每周都会发好几个版本。下面几项最容易过时：各套餐能用的模型和额度规则；Claude 模型在 Antigravity 里的版本和可用范围；权限预设的名字和默认值；CLI 和 Gemini CLI 之间的功能差距；服务条款里关于第三方工具的规定；支持的国家和地区名单。动手之前，建议先看一眼 Antigravity 官网的价格页、模型页和更新日志。

**相关阅读**：

- [3分钟搞懂AI代码助手](../02-ai-code-assistant/README.md) - Antigravity 和 Cursor、Claude Code 这些工具怎么选
- [3分钟搞懂Cursor](../03-cursor/README.md) - 同样从编辑器走向「管理多个 Agent」的 AI 编程软件
- [3分钟搞懂Claude Code](../06-claude-code/README.md) - Anthropic 的终端编程 Agent，可以和 agy 对照着看
- [3分钟搞懂Codex](../07-codex/README.md) - OpenAI 的编程 Agent，同样支持 AGENTS.md
- [3分钟搞懂OpenCode](../09-opencode/README.md) - 开源的终端编程 Agent，可以接入 Gemini API Key 和国产模型
- [3分钟搞懂Trae](../04-trae/README.md) - 国内可以直接使用的同类工具，也经历过拆分和合并
- [3分钟搞懂国产AI编程工具](../05-chinese-ai-coding-tools/README.md) - 国内开发者的替代选择
- [3分钟搞懂Gemini](../../03-models/03-gemini/README.md) - Antigravity 里的主力模型，以及 Google AI 各档套餐
- [3分钟搞懂Google AI](../../04-ecosystem/03-google-ai/README.md) - Antigravity 背后的公司布局
- [3分钟搞懂Agent沙箱与权限](../../07-agent-engineering/08-sandbox-and-permissions/README.md) - 为什么 Turbo 模式这么危险
- [3分钟搞懂多智能体协作](../../07-agent-engineering/10-multi-agent/README.md) - 主 Agent 派出子代理分头干活的原理

**资料来源**：

- Google Developers Blog，Build with Google Antigravity, our new agentic development platform（2025-11-20）：https://developers.googleblog.com/en/build-with-google-antigravity-our-new-agentic-development-platform/
- Google Blog，Building the agentic future: Developer highlights from I/O 2026（2026-05-19）：https://blog.google/innovation-and-ai/technology/developers-tools/google-io-2026-developer-highlights/
- TechCrunch，Google launches Antigravity 2.0 with an updated desktop app and CLI tool（2026-05-19）：https://techcrunch.com/2026/05/19/google-launches-antigravity-2-0-with-an-updated-desktop-app-and-cli-tool/
- Google Developers Blog，An important update: Transitioning Gemini CLI to Antigravity CLI（2026-05-19）：https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/
- Google Antigravity 官方文档，Getting started（产品形态、编辑器插件、CLI 安装和模式、SDK）：https://antigravity.google/docs/getting-started?tab=cli
- Google Antigravity 官方文档，Models（各套餐可用模型、Orchestrator）：https://antigravity.google/docs/models
- Google Antigravity 官方文档，Plans（额度规则、AI 积分、自带 API Key）：https://antigravity.google/docs/plans
- Google Antigravity 价格页（各套餐额度、企业版价格）：https://antigravity.google/pricing
- Gemini 订阅页（Google AI Plus、Pro、Ultra 美国价格）：https://gemini.google/subscriptions/
- Google Antigravity 官方文档，Artifacts：https://antigravity.google/docs/artifacts
- Google Antigravity 官方文档，Subagents（子代理定义方式、浏览器 Agent）：https://antigravity.google/docs/subagents
- Google Antigravity 官方文档，Rules（AGENTS.md、GEMINI.md、大小限制和读取范围）：https://antigravity.google/docs/rules
- Google Antigravity 官方文档，Permissions（权限预设、Remote Agents 默认设置、规则优先级）：https://antigravity.google/docs/permissions
- Google Antigravity 官方文档，FAQ（支持的国家和地区、年龄限制、Workspace 账号、企业账号）：https://antigravity.google/docs/faq
- Google Antigravity 服务条款（第三方工具使用规定）：https://antigravity.google/terms
- Google Antigravity 更新日志（v2.34.0 至 v2.39.0）：https://antigravity.google/changelog
- Alphabet 2026 年第二季度财报，Sundar Pichai 发言（周活跃用户）：https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q2-2026/
- Pillar Security，Prompt Injection Leads to RCE and Sandbox Escape in Antigravity（2026-04-20）：https://www.pillar.security/blog/prompt-injection-leads-to-rce-and-sandbox-escape-in-antigravity
- Google Antigravity 官方文档，Browser（浏览器 Agent 截图）：https://antigravity.google/docs/browser
- MLQ.ai，Google's new Antigravity terms limit bans to the app, not Google accounts（2026-12-01）：https://mlq.ai/news/googles-new-antigravity-terms-limit-bans-to-the-app-not-google-accounts/
- Wikipedia，Google Antigravity（Windsurf 授权交易、2.0 拆分、硬盘被清空事件、安全漏洞、OpenClaw 封禁）：https://en.wikipedia.org/wiki/Google_Antigravity

---

← 上一篇：[3分钟搞懂Codex](../07-codex/README.md) ｜ [返回目录](../README.md) ｜ 下一篇：[3分钟搞懂OpenCode](../09-opencode/README.md) →
