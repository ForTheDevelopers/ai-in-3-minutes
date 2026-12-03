# 3分钟搞懂Midjourney

> ⭐入门 · 阅读时间 3分钟 · 更新于 2026-11-12
>
> Midjourney 没拿过外部投资，靠订阅盈利，默认模型是 V8.2，V9 预计一个月内发布。本文讲清它审美强、听话弱的原因，思考模式和编辑模型补了什么，四档套餐怎么选，生成的图能不能商用，迪士尼官司打到哪一步，以及国内能用的同类工具。

## 一句话定义

**Midjourney** = 一家总部在美国旧金山的独立 AI 公司，你输入一段画面描述，或者再加上几张参考图，它就能生成图片，也能把图片变成几秒钟的短视频。它从来没有拿过外部投资，靠用户订阅就实现了盈利，出图的审美一直是它最大的招牌。

截止 2026 年 11 月，Midjourney 的默认模型是 **V8.2**。官方在 11 月 11 日的 Office Hours（每周一次的线上答疑会）上说，下一代 **V9** 预计在 30 天内发布。

## 不融资、团队小，靠订阅盈利

Midjourney 的创始人是 **David Holz**，他之前联合创办了做手势识别的 Leap Motion。Midjourney 在 2022 年 7 月开放公测，同年 8 月 Holz 在接受采访时就说公司已经盈利了。

和其他动辄融资几十亿美元的 AI 公司比，Midjourney 的经营方式很特别：

- **融资**：至今没有接受过任何外部风险投资，Holz 多次公开拒绝过投资人，公司的决定权一直在自己手里。
- **团队**：公司没有公布过员工人数，第三方的估算从几十人到一百多人不等，不过不管按哪个数字算，在同等收入的 AI 公司里都算是非常小的团队。
- **收入**：Holz 在 2023 年说过收入已经“明显超过 2 亿美元”；第三方机构估算 2025 年的收入在 5 亿美元左右。这个数字不是官方公布的，仅供参考。

2025 年 8 月，Meta 宣布和 Midjourney 合作，授权使用它的“美学技术”，用在 Meta 未来的 AI 模型和产品里，两家的研究团队也会进行技术合作。**这是技术授权，不是收购**，Holz 当时也明确表示，Midjourney 会继续保持独立，也仍然没有外部投资人。

![Alexandr Wang 在 X 上宣布 Meta 和 Midjourney 合作的帖子](images/01-alexandr-wang-meta-midjourney-post.jpg)
*图注：2025 年 8 月 22 日，Meta 首席 AI 官 Alexandr Wang 在 X 上宣布这次合作，原文写的是“授权使用 Midjourney 的美学技术（license their aesthetic technology），用在我们未来的模型和产品里”，用的是 license（授权）这个词，并不是收购。*

这件事也说明了 Midjourney 的价值在哪里：Meta 自己有大量的算力和研究人员，但在“让图片好看”这件事上，它还是选择了花钱买 Midjourney 的技术。

## 怎么用：网页版是主力，没有官方 API

Midjourney 早期只能在 Discord（一个海外的社群聊天软件）里使用，在频道里输入 `/imagine` 加上描述，机器人就会帮你画图。这种方式让所有人的作品和提示词都公开在频道里，大家可以互相学习，但对新手来说门槛也比较高。

2024 年 8 月，网页版对所有用户开放，现在新用户直接在官网上就可以完成出图和编辑，Discord 的方式也仍然保留着。另外，Midjourney 还有一个测试版网站 alpha.midjourney.com，新功能一般会先在这里上线，测试一段时间之后再搬到正式网站。

**网页版的基本用法**：

```
1. 打开 midjourney.com，登录并订阅
2. 在输入框里写下画面描述（英文效果更好）
3. 一次生成 4 张图
4. 选中满意的图，可以放大、生成变体、局部重绘，或者直接做成视频
```

如果你是开发者，需要注意一点：**截止目前，Midjourney 还没有推出官方的 API**。网上搜到的各种“Midjourney API”，基本都是第三方用账号模拟操作的方式来调用，Midjourney 的服务条款是禁止用自动化工具访问服务的，所以接入自己的产品之前一定要想清楚封号的风险。2026 年 10 月，Midjourney 开始小范围招募用户测试它的 MCP（一种让 AI 助手直接调用外部工具的协议），这是目前离“官方接口”最近的一步，不过还只是申请制的测试，什么时候正式开放、怎么收费都还没有公布。

## 审美是它的强项，听话程度一直是短板

Midjourney 以“开箱即美”著称：不需要复杂调参，随便写一句描述，出来的图通常就很有设计感，光影、构图、质感都比较讲究。很多人第一次用就会被这一点打动。

但它也有一个长期被吐槽的问题：**审美强，但不一定完全按你说的画**。比如描述里写了“左边一只猫、右边一只狗、中间放一个红色杯子”，它可能会画出一张很好看的图，但位置、数量或者颜色对不上。ChatGPT、Google Gemini 这类大厂的生图工具正好相反，它们背后是大语言模型，对复杂指令的理解更强，改图时也可以直接用聊天的方式说“把杯子换成蓝色”。

所以 Midjourney 这两年的更新，很多都是在补“听话”这块短板：

- **V8 系列提升了理解能力**：2026 年 3 月开放测试的 V8，出图速度大约是 V7 的 5 倍，支持原生 2K 高清输出，对长描述的理解也明显变好了。图里写字也靠谱了很多，只需要把想要的文字用英文引号括起来写进描述里，不过还是短的英文短语效果最好。
- **V8.2 编辑模型，可以用一句话改图**：2026 年 8 月 27 日开放测试，可以直接用文字指令修改图片，一次最多参考 4 张图，同时支持局部重绘和向外扩图。
- **思考模式，先检查再重画**：2026 年 10 月在测试版网站上线，用 V8.2 生成的图片可以点“Rerun (Thinking)”按钮，系统会先检查这张图哪里和描述不符，比如少画了物体、布局不对、文字写错，然后再重新生成一次。官方的说法是它能提升对描述的还原度、文字排版和画面的一致性，但没有公布具体的测试数据。

![动画：思考模式按提示词逐项检查画面，把对不上的地方圈出来，重画之后再逐项打勾](images/01-thinking-inspect.gif)

另外，Midjourney 也给了几种不用写长描述就能控制风格的方法：

- **风格参考**（sref）：上传一张图，或者用一串风格代码，让新图沿用同样的画风。
- **个性化**（Personalization）：你给一批图片打分、挑出自己喜欢的，它会总结出你的审美偏好，之后出图时自动往这个方向靠。
- **情绪板**（Moodboard）：把一组参考图放在一起，作为一整套风格来参考。

这些功能对需要保持统一视觉风格的场景很有用，比如一个系列的文章配图、一套品牌海报。

## V9 预计一个月内发布

根据 11 月 4 日和 11 日两次 Office Hours 的内容，V9 目前已经确定的方向有这些：

- **新的基础模型和新的放大器**，不打算再单独做预览版，准备一次性发布。
- **重点改进文字渲染**，以及一致性、对描述的还原度和细节，官方也提前说了发布时还会有一些处理不好的情况。
- **思考模式会成为 V9 的一部分**。目前它会让画面的审美稍微变差一点，团队正在调，目标是让它成为默认选项。
- **默认的审美风格和个性化设置基本不变**，老用户不用重新适应。
- **价格可能会上涨**，官方提到 V9 的出图成本可能是现在的两倍，但还没有最终确定。

另外，新版的 Niji（专门画动漫二次元风格的模型）也在测试中，可能会比 V9 更早单独发布。更远一点的计划里，还包括 V10、视频模型的升级、3D 生成，以及一台专门用来创作图片的硬件设备，这些都还在早期阶段，没有具体时间。

需要注意的是，Office Hours 是团队在答疑会上分享的计划，并不是正式的发布承诺，具体的发布时间和价格以官方公告为准。

## 视频：目前只能“图生视频”

2025 年 6 月，Midjourney 推出了第一个视频模型 V1。它的用法是先有一张图，再让这张图动起来，生成一段 5 秒的短视频，每次可以往后延长约 4 秒，最多延长 4 次，总长度在 21 秒左右。同年 8 月又增加了 720p 的 HD 视频模式，不过Basic 套餐用不了。

和专门做视频的工具比，Midjourney 的视频模型更新得比较慢，到现在还是 V1，也不能直接用文字生成视频。一个视频任务消耗的出图时长，大约是一次出图的 8 倍，所以如果你的主要需求是做视频，即梦、可灵这类专门的视频工具会更适合一些。

## 订阅怎么选？

Midjourney 没有免费试用，网页版和 Discord 都需要先订阅才能用。按月付费的价格如下：

| 套餐 | 月费 | 快速出图时长 | 慢速模式 | 隐身模式 | 适合谁 |
|------|------|------------|--------|--------|--------|
| Basic | $10 | 约 3.3 小时 | 无 | 无 | 偶尔用用、试试效果 |
| Standard | $30 | 15 小时 | 图片无限出 | 无 | 经常用的个人用户 |
| Pro | $60 | 30 小时 | 图片和视频都能用 | 有 | 做商业项目、接客户的活 |
| Mega | $120 | 60 小时 | 图片和视频都能用 | 有 | 重度用户、团队 |

这里解释一下表里的几个概念：

- **快速出图时长**：按 GPU 实际运行的时间来算，不是按张数算。出一组普通的图大约消耗 1 分钟左右，开了高清、用了风格参考或者生成视频，消耗都会成倍增加。
- **慢速模式**：快速时长用完之后，可以切换到排队出图，不再扣时长，只是要等一会儿。Basic 套餐没有这个模式，用完就只能额外购买时长或者升级套餐。
- **隐身模式**：Midjourney 默认会把你生成的图放到公开画廊里，所有人都能看到。如果你做的是还没发布的客户项目，就需要 Pro 以上套餐的隐身模式。

如果选择按年付费，价格相当于打八折。还有一条容易被忽略的规定：**如果你所在的公司年收入超过 100 万美元**，按照服务条款，公司里用它干活的人需要订阅 Pro 或 Mega 套餐才行。

## 生成的图能不能商用？

先说结论：**付费用户可以把生成的图用于商业用途，但这不等于图片就受版权保护，也不等于一定不会侵权**。这里面其实有三个不同的问题。

![一张 AI 生成的图要分开问三个问题：能不能商用、有没有版权、会不会侵权](images/04-framework-commercial-use-three-questions.jpg)

**第一，Midjourney 给不给你用**。按服务条款，付费用户拥有自己生成的图片，可以商用，只要遵守上面说的公司规模规定就可以了。

**第二，别人能不能随便拿走你的图**。在美国，版权局的态度是纯 AI 生成的内容不受版权保护。2023 年 2 月，一本叫《Zarya of the Dawn》的漫画申请版权登记，作者自己写的文字和画面编排拿到了版权，但书里用 Midjourney 生成的图片没有被认可。

![美国版权局关于《Zarya of the Dawn》的版权登记决定书](images/02-copyright-office-zarya-letter.jpg)
*图注：美国版权局 2023 年 2 月 21 日的决定书第一页。第二段写明：作者 Kristina Kashtanova 是书中文字，以及文字和图片的选择、编排的作者，这部分受版权保护；但书里用 Midjourney 生成的图片“不是人类创作的成果”，所以版权局注销了原来的登记证书，重新发了一份只覆盖她本人创作内容的证书。*

在国内，北京互联网法院 2023 年 11 月判过一起 AI 生成图片的著作权案件，法院认为原告在调整提示词、参数和反复挑选的过程中有足够多的智力投入，所以这张图可以受到保护（这个案子用的是 Stable Diffusion）。所以如果你很在意图片的版权，**尽量保留自己的创作过程，比如提示词的修改记录、后期加工的文件**。

**第三，图里的内容会不会侵犯别人的权利**。就算你付了钱，生成的图里如果出现了迪士尼角色、明星的脸、品牌商标，照样可能侵权，订阅费解决不了这个问题。

## 和好莱坞的版权官司还没打完

Midjourney 现在面对的诉讼，主要有下面几起：

- **迪士尼、环球影业和华纳兄弟探索**：迪士尼和环球在 2025 年 6 月联合起诉 Midjourney，认为它能随意生成达斯·维达、小黄人等受版权保护的角色；同年 9 月华纳兄弟探索也提起了诉讼，11 月两个案子被合并审理。2026 年 9 月，法官批准了一项方案，要求 Midjourney 把训练 V4 到 V8 图片模型和视频模型用的全部数据，复制一份交给片方的律师和专家检查。11 月 9 日专家证据交换已经结束，11 月 23 日是双方提交简易判决动议的截止日期，目前还没有确定开庭时间，也没有和解的消息。

![迪士尼和环球起诉书第 28 页，左边是 Midjourney 生成的达斯·维达，右边是电影原片截图](images/03-disney-complaint-darth-vader.jpg)
*图注：迪士尼和环球 2025 年 6 月提交的起诉书第 28 页。片方输入提示词“Darth Vader walking around the Death Star with a red lightsaber”（达斯·维达拿着红色光剑在死星里走），左栏是 Midjourney 生成的图，右栏是《星球大战》电影里的原片截图。整份起诉书有 110 页，像这样的对比图有几十组，涉及小黄人、钢铁侠、辛普森一家等角色。*
- **汽车图库公司 EVOX**：2026 年 7 月起诉 Midjourney，指控它用了数万张受版权保护的汽车照片来训练模型。
- **艺术家集体诉讼**：2023 年 1 月，几位插画师联合起诉了 Stability AI、Midjourney 和 DeviantArt。这个案子目前还在证据交换阶段，简易判决的听证已经推迟到了 2027 年 2 月。

这几个案子的核心问题都是一样的：**用受版权保护的作品训练 AI 模型，到底算不算合理使用**。它们的判决结果，会直接影响整个 AI 图像行业的训练方式，也会影响用户能不能放心地商用 AI 生成的图片。

## 和其他生图工具怎么选？

现在能生图的工具很多，下面按几类常见的工具做个对比：

| 对比项 | Midjourney | ChatGPT、Gemini 生图 | Stable Diffusion、FLUX 等开源模型 |
|------|-----------|-----------------|-----------------|
| 开箱效果 | 审美最稳定 | 好，偏写实和准确 | 看模型和调教水平 |
| 听懂复杂指令 | 一般，正在补 | 强 | 一般 |
| 改图方式 | 编辑器、局部重绘、文字指令 | 直接在聊天里说 | 需要插件和工作流 |
| 精确控制 | 一般 | 一般 | 强（ControlNet 等插件） |
| 费用 | $10–120/月，没有免费版 | 有免费额度，会员更多 | 软件免费，需要自己的显卡或云服务 |
| 隐私 | 默认公开，Pro 以上可隐身 | 不公开 | 本地运行，完全私有 |
| 开发者接入 | 没有官方 API | 有官方 API | 可以自己部署 |

从这张表可以看出，**如果你最看重画面好不好看，比如做海报、封面、概念设计，Midjourney 仍然是很好的选择**；如果你需要图片严格按要求来画，或者要在产品里批量调用，大厂的生图工具和开源模型会更合适一些。

## 国内可以用什么

Midjourney 在国内访问和付费都不太方便，如果你主要是想做 AI 绘画，国内也有不少同类工具可以选择：

- **悠船**：运营方称是 Midjourney 官方授权的中文版，用的也是 Midjourney 的模型，目前已经提供了 V8 系列，国内可以直接访问和付费。
- **即梦**（字节跳动）：图片和视频都能做，中文描述理解得很好，也能在图里写中文。
- **可灵**（快手）：视频生成能力很强，也能生图。
- **通义万相**（阿里）、**腾讯混元**：大厂出品，和自家的产品打通得比较好。
- **LiblibAI**：国内的开源模型平台，可以在线使用 Stable Diffusion、FLUX 等模型和社区分享的风格模型，不用自己配显卡。

如果你主要是做中文海报、需要在图里写中文字，国内的工具反而会更适合你。

## 时效性提醒

Midjourney 的更新非常频繁，下面这些内容最容易过时：

- **V9**：官方预计在 30 天内发布，具体的功能、价格和发布时间以正式公告为准
- **测试中的功能**：思考模式、MCP 都还在测试阶段，正式上线时的功能和收费方式可能会有变化
- **版权诉讼**：迪士尼等片方的案子马上进入简易判决阶段，随时可能有新进展

**建议**：以官网和官方更新日志为准

- 官网：https://www.midjourney.com
- 更新日志：https://updates.midjourney.com

💬 **互动话题**：你现在做 AI 配图主要用哪个工具？V9 发布之后，你会考虑回到 Midjourney 吗？

📖 **相关阅读**：

- [3分钟搞懂生成式AI](../../02-core-capabilities/01-generative-ai/README.md) - AI 绘画背后的基本原理
- [3分钟搞懂多模态AI](../../04-advanced/03-multimodal-ai/README.md) - AI 怎么同时理解文字和图片
- [3分钟搞懂Meta AI](../04-meta-ai/README.md) - 授权使用了 Midjourney 技术的大厂
- [3分钟搞懂中国AI公司版图](../10-china-ai-landscape/README.md) - 即梦、可灵、通义万相背后的公司

**资料来源**：

- Midjourney 官方更新日志：https://updates.midjourney.com
- Midjourney 官方，V8.2 编辑模型：https://updates.midjourney.com/edit-model-for-v8
- Midjourney 官方，测试思考模式：https://updates.midjourney.com/testing-thinking-mode/
- Magica，Midjourney 在 V8.2 上测试思考模式（2026-10-08）：https://magica.com/news/midjourney-thinking-mode-image-generation
- Creativity AI #101，2026 年 11 月 11 日 Office Hours 纪要：https://geekycuriosity.substack.com/p/creativity-ai-101-midjourney-v9-is
- Maverick Frame，Midjourney V9 已知信息汇总（2026-11-12）：https://maverickframe.com/blog/midjourney-latest-version/
- Wikipedia，Midjourney 词条（版本时间线、诉讼时间线）：https://en.wikipedia.org/wiki/Midjourney
- The Decoder，V8 发布：https://the-decoder.com/midjourney-v8-rolls-out-with-5x-faster-generation-but-charges-4x-more-for-its-best-features/
- TechCrunch，Midjourney 推出首个视频模型：https://techcrunch.com/2025/06/18/midjourney-launches-its-first-ai-video-generation-model-V1
- Engadget，Meta 授权 Midjourney 技术：https://engadget.com/ai/meta-is-licensing-midjourneys-ai-image-and-video-tech-120012178.html
- Bloomberg，Meta To License AI Lab Midjourney's Tech（2025-08-22）：https://www.bloomberg.com/news/articles/2025-08-22/meta-to-license-ai-lab-midjourney-s-tech-in-new-partnership
- Alexandr Wang 在 X 上宣布与 Midjourney 合作（2025-08-22，配图 1）：https://x.com/alexandr_wang/status/1958983843169673367
- Disney Enterprises, Inc. v. Midjourney, Inc. 起诉书，No. 2:25-cv-05275，美国加州中区联邦地区法院（2025-06-11，配图 3 出自第 28 页）：https://storage.courtlistener.com/recap/gov.uscourts.cacd.973999/gov.uscourts.cacd.973999.1.0_6.pdf
- PayAuthors，法官批准 Midjourney 训练数据交付方案（2026-09-29）：https://payauthors.com/news/2026-09-29-midjourney-training-data-production-order
- Lawsuit Signal，Disney v. Midjourney 案件时间线：https://lawsuitsignal.com/disney-midjourney-lawsuit/
- ChatGPT Is Eating the World，Andersen v. Stability AI 日程推迟：https://chatgptiseatingtheworld.com/2026/02/03/sarah-andersens-copyright-lawsuit-the-1st-filed-v-ai-companies-gets-pushed-back-again-at-her-request/
- 美国版权局，Zarya of the Dawn 登记决定（2023-02-21，配图 2 出自第 1 页）：https://www.copyright.gov/docs/zarya-of-the-dawn.pdf
- Kie.ai，Midjourney MCP 测试招募：https://kie.ai/blog/midjourney-mcp
- Latka，Midjourney 收入与团队估算：https://getlatka.com/companies/midjourney

---

⬅️ 上一篇：[3分钟搞懂Mistral AI](../07-mistral-ai/README.md) ｜ [📚 返回目录](../README.md) ｜ 下一篇：[3分钟搞懂英伟达（NVIDIA）](../09-nvidia/README.md) ➡️
