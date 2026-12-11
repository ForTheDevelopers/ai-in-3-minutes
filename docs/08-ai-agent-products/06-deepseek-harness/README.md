# 3分钟搞懂DeepSeek Harness

> ⭐⭐中级 · 更新于 2026-12-06
>
> DeepSeek Harness 是 DeepSeek 开源的通用智能体，能办公也能写代码，连 Agent 循环和界面都是可以替换的插件。本文讲清一切皆插件有什么用、四种模式怎么选、费用怎么算，以及默认上传会话日志等要注意的问题。

## 一句话定义

**DeepSeek Harness**（简称 **DSH**）是 DeepSeek 开源的**通用智能体**：你在桌面应用或网页里交代一件事，它会调用大模型来拆解任务，然后自己读写文件、执行命令、搜索资料，把事情做完。它和同类产品最大的不同，是整个软件都由插件拼成，哪一部分不合适，你都可以换掉，或者让它自己写一个新的。

先区分一下名字。**Harness** 本来是一类东西的统称，指包在大模型外面、让模型能真正干活的那一整套程序，包括工具、权限、循环、上下文管理等。DeepSeek Harness 是其中一个具体的产品，只是直接用了这个词当名字。它也不是大模型，干活时需要连接 DeepSeek 或者其他厂商的模型。

它在 2026 年 8 月 13 日以 MIT 协议开源，刚开始要用命令行启动，9 月底推出了桌面版。桌面版出来之后，用的人增长得很快：只统计使用官方 API 的用户，9 月 30 日的日活是 27.1 万（7 天平均），到 11 月 4 日当天已经有 154 万。

举个例子，你可以选中一个放着销售报表的文件夹，跟它说「给这份报表补上同比和环比两列，再写一份 300 字的分析」。它会先打开表格看清楚有哪些列，再写一段脚本来计算，最后把改好的表格和分析文档放回文件夹里。换成一个代码仓库，你也可以让它定位 bug、修改代码，并且把测试跑一遍。

![DeepSeek Harness 桌面版界面](images/01-dsh-desktop.jpg)
*DeepSeek Harness 官网展示的桌面版界面：左边是工作区和历史任务，右边是对话区，输入框下面可以选择权限和模型*

## 「一切皆插件」，到底拆到了什么程度？

很多软件都支持插件，比如浏览器和代码编辑器。不过它们通常有一个固定的核心，插件只能在核心留好的位置上增加功能，核心本身是动不了的。

DeepSeek Harness 没有这样一个固定的核心。下面这些在别的产品里属于「内核」的部分，在它这里也都是插件：

| 组成部分 | 负责什么 | 换掉它可以做什么 |
|---|---|---|
| 模型适配器 | 连接不同厂商的大模型 | 接入公司内部的模型网关 |
| 工具 | 读写文件、执行命令、搜索网页 | 增加一个查询公司工单的工具 |
| Agent 循环 | 决定什么时候调用模型、什么时候执行工具 | 换成自己设计的执行流程 |
| 沙箱和审批 | 限制能改哪些文件、哪些操作要先问你 | 按团队的要求加上更严格的规则 |
| 会话存储 | 保存对话和执行记录 | 把记录存到自己的系统里 |
| 界面 | 侧边栏、设置页、输入框 | 增加一个项目笔记页面 |

我们可以用组装电脑来理解这件事。普通软件的插件像是给笔记本电脑接一个 U 盘或者鼠标，机器里面的东西你是换不了的；DeepSeek Harness 更像一台台式机，显卡、硬盘、电源都是独立的零件，官方先帮你装好了一套能直接用的，之后你想换哪个就换哪个。

零件能随便换，前提是拆下来的时候不能留下问题。比如一个插件启动了定时器、注册了工具，卸载以后这些东西如果还在后台运行，用久了整个软件就会出问题。DeepSeek Harness 底层用的是一个叫 **Cordis** 的插件框架，它会记住每个插件做过哪些改动，卸载时再逐个撤销：

```ts
import type { Context } from '@deepseek-ai/cordis'

export const name = 'heartbeat'

export function apply(ctx: Context) {
  ctx.effect(() => {
    // 插件加载时启动定时器
    const timer = setInterval(() => console.log('heartbeat'), 5000)

    // 返回清理函数, 插件卸载时由框架自动执行
    return () => clearInterval(timer)
  })
}
```

这段代码就是一个完整的插件。框架还会管理插件之间的依赖关系，一个插件需要用到的服务准备好之后，它才会被加载。所以很多插件装上就能用，不需要重启整个软件。

## 不会写代码，也能让它给自己加功能

如果插件都要自己动手写，那么大部分人是用不上的。DeepSeek Harness 为此提供了一个**创造模式**：你用一句话描述想要的功能，它来编写插件、安装插件，并且检查能不能正常运行。

官网演示的例子是「帮我写一个番茄时钟插件」。它的执行过程大概是这样的：

```text
你: 帮我写一个「番茄时钟」插件
  ↓
加载插件开发的技能文档, 了解插件应该怎么写
  ↓
检查正在运行的界面, 找到适合放悬浮窗的位置
  ↓
写出插件代码, 并且安装到当前的 DeepSeek Harness 里
  ↓
发现问题继续修改, 最后确认插件正常运行
```

演示里整个过程用了 5 分 24 秒，做完之后，界面上就多了一个可以倒计时的悬浮窗。它能做到这一点，是因为界面本身也是插件，Agent 可以查到界面上有哪些位置能放东西，再把新功能加进去。

![番茄时钟插件做好之后的效果](images/02-pomodoro-plugin.jpg)
*DeepSeek Harness 官网演示：只说了一句话，就得到一个能用的番茄时钟悬浮窗*

除了增加界面，你还可以让它写一个读取测试报告的工具，或者在标准模式的基础上，创建一个专门做代码审查的模式。到 11 月初，第三方插件已经有大约 3.5 万个，约 60% 的活跃用户制作或者安装过至少一个第三方插件。

不过插件数量多，不代表每个都好用。DeepSeek Harness 还在快速更新，核心接口也会变化，为旧版本写的插件，升级之后可能就加载不了了。如果你的日常工作依赖某个插件，升级前最好先确认它支持新版本。

## 四种模式，该怎么选？

新建任务时，你可以选择一种模式。不同的模式，给 Agent 配的工具和工作方式是不一样的：

| 模式 | 特点 | 适合的任务 |
|---|---|---|
| **标准模式** | 直接调用文件、搜索、终端等工具，也支持技能、计划和子智能体 | 日常办公、写代码、整理资料 |
| **PTC 模式** | 模型先写一段程序，再由程序批量调用工具 | 检查几百个文件、统计日志、去重汇总 |
| **创造模式** | 专门用来编写插件和创建新模式 | 给 DeepSeek Harness 增加功能 |
| **极简模式** | 只保留终端和图片读取等少量能力 | 测试和对比模型的基础表现 |

这里面 **PTC 模式**的名字不太好理解，它是 Programmatic Tool Calling 的缩写，意思是「用程序来调用工具」。比如你要统计 200 个日志文件里出现最多的错误，如果让模型一个一个去读，这些日志内容都要放进上下文里，又慢又费 token。在 PTC 模式下，模型会写一段程序，由程序去读取这 200 个文件并完成统计，最后只把汇总结果交给模型。

![逐个读取日志和 PTC 模式的区别](images/04-comparison-ptc-mode.jpg)

大多数情况下，用标准模式就够了。当你的任务是对一大批文件做同样的处理时，可以换成 PTC 模式试一下。极简模式虽然名字看起来简单，但它去掉了计划、技能这些辅助能力，并不适合新手。

## 怎么安装，能连接哪些模型？

安装方式有两种：

- **桌面版**：在官网下载，支持 Apple 芯片的 Mac 和 64 位 Windows，不需要自己配置环境，比较适合大部分用户。
- **命令行启动**：电脑上先装好 Node.js，然后运行下面这条命令，它会在浏览器里打开操作界面，更适合开发者。

```bash
npx @deepseek-ai/dsh web
```

打开之后，先登录 DeepSeek 账号或者填入 API Key，再选择一个文件夹作为**工作区**，就可以开始交代任务了。DeepSeek 的服务在国内就能直接使用。

模型不是只能用 DeepSeek 的。在「设置 → 模型」里，你可以添加 Kimi、GLM、OpenAI、Anthropic 等厂商，填上对应的 API Key 就行；公司自己部署的模型，只要接口兼容 OpenAI、Anthropic 或者 Gemini 的格式，也可以接进来。

![DeepSeek Harness 的模型设置页面](images/03-model-settings.jpg)
*官方文档里的模型设置页面：上面填 DeepSeek 的 API 密钥，其他厂商从最下面的「添加模型提供商」里添加*

如果你之前用过其他编程 Agent，项目里的 `AGENTS.md` 和 `CLAUDE.md` 它都会读取，不用重新写一份。放在 `.agents/skills` 目录下的技能，它也能直接使用。

办公软件方面，官方正在测试版里提供飞书、钉钉、企业微信、腾讯文档、腾讯会议、Notion 等插件，授权之后，它就能在对话里使用这些服务。在飞书、QQ、Telegram 里给它发消息派活，也是测试版里的实验功能。如果你用命令行的默认方式安装，目前还用不到这两类功能，需要等后续版本更新。

## 软件免费，费用花在模型上

DeepSeek Harness 本身是免费的，你付的是调用模型的费用。如果用 DeepSeek 官方的模型，价格如下：

| 每百万 token | DeepSeek Flash（空闲 / 高峰） | DeepSeek V4 Pro（空闲 / 高峰） |
|---|---|---|
| 输入，缓存命中 | 0.02 元 / 0.04 元 | 0.15 元 / 0.30 元 |
| 输入，缓存未命中 | 1 元 / 2 元 | 4.5 元 / 9 元 |
| 输出 | 4 元 / 8 元 | 13.5 元 / 27 元 |

高峰时段是工作日的 9:00～12:00 和 14:00～18:00，其余时间，包括周末和法定节假日，都按空闲时段计算，价格便宜一半。

单价看起来很低，但是 Agent 消耗的 token 要比普通聊天多得多。按官方公布的数据，11 月 4 日这一天，154 万用户一共消耗了大约 92 万亿 token，平均下来每个人大约是 6000 万。这是因为 Agent 每执行一步，都要把前面的对话和工具结果重新发给模型，一个任务执行几十步，同样的内容就会被重复发送几十次。

好在重复发送的内容大部分可以命中缓存。从上面的表格可以看出，Flash 模型命中缓存的输入价格，只有未命中时的五十分之一。想要控制费用，可以从以下几点入手：

- 日常任务先用 Flash，遇到它处理不好的任务，再换成 Pro；
- 不同的任务分开新建会话，不要把所有事情都放在一个会话里聊；
- 批量处理、定时任务这类不着急的工作，放到晚上或者周末运行，它自带的自动化任务就能设置运行时间。

## 它和 WorkBuddy、OpenClaw、Claude Code 有什么区别？

这几个产品都能自己动手干活，不过侧重点不一样：

| 产品 | 主要定位 | 是否开源 | 适合的人 |
|---|---|---|---|
| **DeepSeek Harness** | 办公和编程都能做，所有部分都可以改 | 是，MIT 协议 | 想用便宜的模型，又愿意自己定制的人 |
| **WorkBuddy** | 腾讯的办公智能体，和微信、腾讯文档等产品打通 | 否 | 希望装好就能用的上班族和企业团队 |
| **OpenClaw** | 一直在后台运行，在聊天软件里派活 | 是，MIT 协议 | 想要一个随时在线的个人助理的人 |
| **Claude Code** | 以编程为主的 Agent | 否 | 主要用来写代码、能使用 Claude 服务的开发者 |

如果你主要是做文档和表格，不想花时间研究设置，WorkBuddy 这类成熟的办公产品会更省心。如果你经常觉得「这个工具要是能改一下就好了」，DeepSeek Harness 会更适合你。

## 使用 DeepSeek Harness 时，需要注意哪些问题？

**会话日志默认会上传给 DeepSeek。** 当你使用 DeepSeek 官方模型时，它会在请求里附带这次会话的完整记录，包括你的消息、模型的回复和工具执行的结果，用途写的是「帮助改进 DeepSeek 模型与产品」。如果你处理的是公司代码或者客户资料，建议在开始使用前，先到「设置 → 通用设置」里关闭「在使用官方模型 API 时上传 Session Log」。还有一点需要注意，关闭之后如果又重新打开，关闭期间的记录也会被补传上去。另外，关掉这个开关只是不再上传日志，模型处理任务时需要的内容，还是会发送给你选择的模型厂商。

**插件不受沙箱限制。** 沙箱管的是 Agent 执行的操作，默认的「工作区内修改」权限，会把文件写入限制在你选择的文件夹里，超出范围时需要你来批准。但是插件安装之后，代码是直接在主程序里运行的，工作区沙箱管不到它。所以安装第三方插件，相当于在电脑上安装一个陌生人写的软件，一定要先确认来源，有条件的最好看一下源代码。

**不要随便开启「完全权限」。** 在这个模式下，它可以修改工作区以外的文件，执行命令前也不会再询问你。另外，沙箱主要限制的是文件写入，并不限制联网，所以密钥、客户名单这类敏感文件，最好不要放在它能读到的地方。

**旧版本一定要升级。** 8 月底，它被发现了一个严重漏洞（CVE-2026-82533，CVSS 4.0 评分 9.4）：本地的控制接口没有做好身份验证，被关在沙箱里的程序可以通过这个接口给自己提升权限，并且关掉审批提示。如果这个端口还暴露在公网上，外部的攻击者不需要密码就能执行命令、读取对话记录。这个漏洞在 0.1.2-alpha.1 版本里已经修复，如果你在 8 月装过之后一直没有更新，请尽快升级，也不要把它的端口直接开放到公网上。

**它现在还是预览版。** 官方明确说明，它没有经过安全审计，不能当作可以用于生产环境的软件，以后也会出现不兼容的改动。重要的文件要先做好备份，代码要先提交到 git，再让它动手修改。如果是来路不明的项目，最好放在虚拟机或者容器里运行。

## 时效性提醒

DeepSeek Harness 平均几天就会发布一个版本，下面这些信息最容易变化：

- 模式的名称、默认权限和会话日志上传的默认设置；
- 插件接口，以及旧插件和新版本的兼容情况；
- 办公软件插件、聊天软件接入这类测试版功能，什么时候能在默认版本里使用；
- DeepSeek 模型的价格和高峰时段的划分。

**建议**：

- 官网和桌面版下载：https://deepseek.com/harness/
- GitHub 仓库：https://github.com/deepseek-ai/deepseek-harness

**相关阅读**：

- [3分钟搞懂Harness](../../07-agent-engineering/07-harness/README.md) - Harness 这个概念指的是什么，由哪些部分组成
- [3分钟搞懂DeepSeek模型](../../03-models/06-deepseek-models/README.md) - DeepSeek Harness 默认使用的模型，Flash 和 Pro 怎么选
- [3分钟搞懂DeepSeek](../../04-ecosystem/15-deepseek/README.md) - 背后这家公司的来历和打法
- [3分钟搞懂WorkBuddy](../02-workbuddy/README.md) - 腾讯的桌面办公智能体，装好就能用
- [3分钟搞懂OpenClaw](../01-openclaw/README.md) - 在聊天软件里派活的开源个人智能体
- [3分钟搞懂Pi](../../09-dev-tools/10-pi/README.md) - 同样可以让 Agent 给自己写扩展，但核心做得非常小
- [3分钟搞懂提示词缓存](../../07-agent-engineering/05-prompt-caching/README.md) - 缓存命中为什么能便宜这么多
- [3分钟搞懂Agent沙箱与权限](../../07-agent-engineering/08-sandbox-and-permissions/README.md) - 沙箱能拦住什么，拦不住什么

**资料来源**：

- DeepSeek Harness GitHub 仓库（MIT 协议、安装方式、开发者预览说明，2026-12-06 查询）：https://github.com/deepseek-ai/deepseek-harness
- DeepSeek Harness 官网（桌面版支持的系统、番茄时钟插件演示，桌面版界面图和番茄时钟图截自该页面，2026-12-07）：https://deepseek.com/harness/
- 官方文档，架构（模型适配器、工具、会话日志、Agent 循环都是插件）：https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/architecture.zh.md
- 官方文档，第一个插件（插件写法与自动清理，文中代码据此改写）：https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/user/develop/basic/index.zh.md
- 官方文档，配置模型（第三方厂商与自定义接口，模型设置页面图出自该文档的 v0.2.2-rc.5 版本，MIT 协议）：https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/user/guide/providers.zh.md
- 官方仓库，Agent 预设的界面说明（四种模式的区别）：https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/client/ui-agent-preset/src/client/guide-locales.ts
- 官方文档，应用插件（飞书、钉钉、企业微信、腾讯文档等）：https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/connector/README.zh.md
- 官方文档，会话日志上传（默认开启、关闭位置、重新开启后补传）：https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/session/session-log-deepseek/README.zh.md
- 官方文档，插件管理器（插件代码不受工作区沙箱限制）：https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/boot/plugin-manager/README.zh.md
- 官方文档，进程沙箱（只管控文件，不包括网络）：https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/subsystems/sandbox.zh.md
- 官方安全说明（未经安全审计、使用建议）：https://github.com/deepseek-ai/deepseek-harness/blob/master/SAFETY.zh.md
- DeepSeek Harness Releases（版本记录，办公软件插件和聊天软件接入从 0.2.3 测试版开始提供）：https://github.com/deepseek-ai/deepseek-harness/releases
- DeepSeek API 文档，模型与价格（2026-12-06 查询）：https://api-docs.deepseek.com/zh-cn/quick_start/pricing
- 澎湃新闻，DeepSeek Harness 首次披露：日活用户超 150 万（2026-11-06，日活、token 消耗量、插件数量）：https://www.thepaper.cn/newsDetail_forward_34418447
- arXiv，A Programming Paradigm for Spatiotemporal Composability（2026-08-26，Cordis 的设计论文）：https://arxiv.org/abs/2608.25512
- CVE-2026-82533 漏洞记录（影响版本、评分）：https://nvd.nist.gov/vuln/detail/CVE-2026-82533
- OX Security，DeepSeek Harness 沙箱逃逸漏洞分析（2026-09-08）：https://www.ox.security/blog/cve-2026-82533-deepseek-harness-ai-agent-sandbox-escape/

---

← 上一篇：[3分钟搞懂Manus](../05-manus/README.md) ｜ [返回目录](../README.md)
