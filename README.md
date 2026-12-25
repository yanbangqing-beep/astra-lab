# Astra Lab

**把别人用 GPT-6.3 Astra 做成的开源项目、工具和派单写法，收成一份能直接复用的中文索引。** 每条都带来源、许可证与"能不能照着派活"的判断。
**An index of things people built with GPT-6.3 Astra** — reusable briefs, toolchains and acceptance checks; Chinese-first, entries bilingual.

> 更新：2026-12-25 · 48 条（33 个案例 + 10 个工具与基建 + 5 条研究与测试）· 5 个简报模板 · 每条都带来源 · 今日新增 9 条开源项目（40–48）
> Updated 2026-12-25 · 48 entries (33 builds + 10 tools and infrastructure + 5 research and tests) · 5 brief templates · every entry sourced · 9 new open-source projects today (40–48)

模型于 **2026-12-11** 发布，在 ChatGPT、Codex 和 API 上线（模型名 `gpt-6.3-astra`）。这个仓库不追新闻，只收集**能被再次派活的样本**：别人做成了什么、用了什么栈、简报怎么写的、怎么判断做完了。数字默认是作者自报、我们未复现；核过的会写明。

The model shipped on **2026-12-11** — see [OpenAI's announcement](https://openai.com/index/introducing-gpt-6-3-astra/). This repo collects samples you can hand to the model again: what was built, with what stack, briefed how, and how "done" was judged.

> 给 agent 读的版本：[`llms.txt`](llms.txt) — 全部 48 条压成一页，含分组、文件说明与引用规则。
> For agents: [`llms.txt`](llms.txt) flattens all 48 entries into one page with grouping, files and citation rules.

**站内导航**：[最新开源项目](#最新开源项目--latest-open-source-projects) · [五条上手路径](#五条上手路径--five-ways-in) · [目录](#目录--contents) · [简报模板](#5-个简报模板-ae) · [一个例子](#一个例子从我想做到派单--worked-example) · [收录标准](#收录标准--what-gets-in) · [更新节奏](#更新节奏--cadence) · [许可](#许可--license)

---

## 最新开源项目 · Latest open-source projects

2026-12-25 新收录的 9 条（详见 [项目库](catalog/02-projects.md)）。每条一句话说清"是什么"，再给仓库。

- **40 · [nano-code2video / nanolize](catalog/02-projects.md#40-nano-code2video--nanolize--用公开模型复现gpt-ada-同款4k-代码视频--63)** — NVlabs 把"文字 brief → 4K 代码生成影片"做成了多智能体流水线；Rally in the Rain 单镜 40 秒，515 个 agent 会话 / $4,518.60 / 33 小时（混合模型，非 Astra 独家）。仓库：[NVlabs/nanolize](https://github.com/NVlabs/nanolize)（Apache-2.0）
- **41 · [astra-3d-studio](catalog/02-projects.md#41-astra-3d-studio--给编程-agent-的3d-工作室一句话需求--threejs--blender--unreal-镜头--63)** — 给编程 agent 的"3D 工作室"：一句话需求 → Three.js / Blender / Unreal 镜头，15 个视觉 study、三遍对照；Astra 是主建模，Opus/Fable 也在团队里。仓库：[0xCodez/astra-3d-studio](https://github.com/0xCodez/astra-3d-studio)（无 LICENSE）
- **42 · [3D-Studio-Astra-6.3](catalog/02-projects.md#42-3d-studio-astra-63--让-blender-镜头变成灰模线框材质成片的分解动画--63)** — 让 Blender 镜头变成"灰模 → 线框 → 材质 → 成片"的分解动画（8 帧起手、96 BPM 步点），附 20 秒样例片。仓库：[DipperPol/3D-Studio-Astra-6.3](https://github.com/DipperPol/3D-Studio-Astra-6.3)（无 LICENSE，41 号的同源衍生）
- **43 · [blood-pico](catalog/02-projects.md#43-blood-pico--用-blood-语言在树莓派-pico-rp2350-上写-game-boy-模拟器--63)** — 用 Blood 语言在树莓派 Pico (RP2350) 裸机上写 Game Boy 模拟器；Astra 的使用证据只在作者 X 帖。仓库：[chalkers/blood-pico](https://github.com/chalkers/blood-pico)（MIT）
- **44 · [TEMPU](catalog/02-projects.md#44-tempu--让-codex默认-gpt-63-astra在时间线旁边做音乐--63)** — 开源 Mac DAW：把 AI 对话放到时间线旁边，Codex 默认 GPT-6.3 Astra（也可 Claude Code / 本地 Ollama）；源码 MIT，官方下载 $29。仓库：[ethanplusai/tempu](https://github.com/ethanplusai/tempu)（MIT）
- **45 · [Anime Train](catalog/02-projects.md#45-anime-train--gpt-63-astra-写的-33-秒动漫镜头镰仓踏切blender-52--63)** — 镰仓踏切的 33 秒动漫镜头，7,315 行 Python 由 GPT-6.3 Astra 在 Voyager 里写；24 个渲染版本全部公开。仓库：[noircpu/anime-train](https://github.com/noircpu/anime-train)（代码 MIT / Blender 文件 CC BY 4.0）
- **46 · [blind-crest](catalog/02-projects.md#46-blind-crest--头盔视角的-threejs-摩托车竞速--63)** — 头盔视角的 Three.js 摩托车竞速（1.87 km、三车、180 Hz 物理）；Astra 归属只在作者 X 帖，仓库 README 未提。仓库：[zavrenn/blind-crest](https://github.com/zavrenn/blind-crest)（MIT）
- **47 · [Downhill](catalog/02-projects.md#47-downhill--apple-silicon-原生单板滑雪游戏objective-c--metal--63)** — Apple silicon 原生单板滑雪游戏，Objective-C++ / Metal；模型分工（Opus 5.6 建渲染器、Astra 6.3 做性能/集成/测试）出自第三方 X 转述，README 未提。仓库：[ethanplusai/downhill](https://github.com/ethanplusai/downhill)（MIT）
- **48 · [Aurora 5 · Atelier](catalog/02-projects.md#48-aurora-5--atelier--持久模式整夜跑出的-webgl2-开放世界驾驶游戏--63)** — 作者 X 帖说 GPT-6.3 Astra 在持久模式下跑了一整夜（约 7 小时）做出的 WebGL2 开放世界驾驶游戏；README 只写 OpenAI Codex。仓库：[thefuturrjfhejh/aurora-atelier](https://github.com/thefuturrjfhejh/aurora-atelier)（无 LICENSE 文件）

近期还有这些值得先看：**39** [awesome-astra-side-channel](catalog/02-projects.md#39-awesome-astra-side-channel--90-条侧信道动手测试笔杆按键声反光唇读--63)（90 条感知极限测试）· **38** [unity-codex-astra-games](catalog/02-projects.md#38-unity-codex-astra-games--让-codex-真去看-unity-的-game-视图--63)（让 Codex 看 Unity Game 视图）· **36** [101-percent-of-astra-6.3](catalog/02-projects.md#36-101-percent-of-astra-63--16-个-agent-skills-给-astra-换一套工作习惯--63)（16 个 Agent Skills 规则包）· **37** [astra-lint](catalog/02-projects.md#37-astra-lint--在-astra-读-agentsmd-之前先给规则做体检--63)（规则文件体检）· **32** [DUT-Modeling](catalog/02-projects.md#32-dut-modeling--24-小时持续模式从空场景重建大连理工凌水校区--63)（24 小时持续模式重建校区）

---

## 五条上手路径 · Five ways in

| 你想做的 | 从哪开始 | 典型产出 |
| --- | --- | --- |
| 网页、小工具、内部评审台 | [简报模板 C](catalog/03-briefs.md) + [工具链](catalog/04-toolchain.md) | 单文件 HTML、Vercel/Pages 部署的站点 |
| 浏览器游戏、3D 场景 | [项目库·游戏与 3D](catalog/02-projects.md#b) + 持续模式 | Three.js 网页游戏、可交互 3D 回放（含 [46 blind-crest](catalog/02-projects.md#46-blind-crest--头盔视角的-threejs-摩托车竞速--63) / [47 Downhill](catalog/02-projects.md#47-downhill--apple-silicon-原生单板滑雪游戏objective-c--metal--63) / [48 Aurora 5](catalog/02-projects.md#48-aurora-5--atelier--持久模式整夜跑出的-webgl2-开放世界驾驶游戏--63)） |
| 视频、动画、配音；代码生成 3D 影片 | [项目库·音视频](catalog/02-projects.md#c)（[40 nanolize](catalog/02-projects.md#40-nano-code2video--nanolize--用公开模型复现gpt-ada-同款4k-代码视频--63) / [45 Anime Train](catalog/02-projects.md#45-anime-train--gpt-63-astra-写的-33-秒动漫镜头镰仓踏切blender-52--63) / [44 TEMPU](catalog/02-projects.md#44-tempu--让-codex默认-gpt-63-astra在时间线旁边做音乐--63) / [41](catalog/02-projects.md#41-astra-3d-studio--给编程-agent-的3d-工作室一句话需求--threejs--blender--unreal-镜头--63) / [42](catalog/02-projects.md#42-3d-studio-astra-63--让-blender-镜头变成灰模线框材质成片的分解动画--63)）+ 原生音视频输入 | 动画、口型对齐、素材再剪辑、Blender 影片 |
| 硬件、实体制造 | [简报模板 E](catalog/03-briefs.md) + [项目库·D 组](catalog/02-projects.md#d)（[43 blood-pico](catalog/02-projects.md#43-blood-pico--用-blood-语言在树莓派-pico-rp2350-上写-game-boy-模拟器--63)） | 外壳/电路/固件原型（仍需人工评审） |
| 想让模型更好用：换壳、编排、接线、验真 | [工具与基建 F 组](catalog/02-projects.md#f-给模型做的工具与基建不是产出是让别人用上它的东西) | harness 配置、多 agent 拓扑、自托管网关、归因工具 |

> 手机上表格会横向滚动；也可以直接点 [项目库目录](catalog/02-projects.md) 按组找条目。

---

## 5 个简报模板 A–E

直接复制就能派单，每个都带"什么时候用 / 怎么算做完 / 常见失败"：[catalog/03-briefs.md](catalog/03-briefs.md)

- **A · 结果倒推式**：你说不清要什么，但知道"拿到结果后我会做什么"——先让它造一个能让你做那个判断的东西（例：MeTube 盲测台）。
- **B · 验收函数派单**：开持续模式前，把"什么算做完"写成可判定的数字（例：28 次试跑全部完赛）。
- **C · 造一个评审台**：做审美/文案选择时，先造匿名的、可打乱的对比界面再让你选。
- **D · 多模态对齐**：有参考视频/录音，要产出字幕、动画或剪辑点——以实际语速为准，给毫秒时间码与依据。
- **E · 分段交付（3D / 硬件）**：实体或复杂装配分四段交付，每段给可验证产物（STL、框图、可点原型）。

---

## 目录 · Contents

- [01 · 官方能力速查](catalog/01-official.md) — 发布信息、能力边界、持续模式怎么开
- [02 · 项目库](catalog/02-projects.md) — **48 条**：33 个案例 + 10 个工具与基建 + 5 条研究与测试，按"网页/游戏/音视频/3D/硬件/基建/研究"分组
- [03 · 简报模板](catalog/03-briefs.md) — 5 个可直接复制的派单写法（A–E），附验收标准
- [04 · 工具链](catalog/04-toolchain.md) — Codex、MCP、常用栈与部署
- [05 · 额度与成本](catalog/05-cost.md) — 套餐、实测账本、什么时候会烧空
- [来源清单](sources.md) — 全部 URL、日期、证据等级（S1–S59）
- [llms.txt](llms.txt) — 给 agent 的一页版
- [English README](README.en.md)

---

## 一个例子：从"我想做"到"派单" · Worked example

Will Francis 想给 YouTube 选题做标题和封面测试。他的做法不是"帮我写 10 个标题"，而是把**拿到标题之后要做的那一步**也交给模型：把候选放进一个假的 YouTube 信息流里，和真实竞品视频混排，用"我自己会不会点"来选。

模型于是造了 **MeTube**：可打乱信息流、逐条换封面换标题、把选中的组合存下来。他没要求过这个工具，也没在自定义指令里写"请顺便造工具"。

这类"顺手造评审台"的产出，在下面的项目库里出现了很多次 —— 它通常是模型对**真实意图**的推断，而不是对字面指令的服从。这就是为什么简报里值得写清"我拿到结果后的下一个动作"。

---

## 收录标准 · What gets in

**收：** 有可访问产出（链接/视频/仓库）· 标注模型版本（6.3 与 6.x 分开标）· 有作者与日期 · 写了技术栈或简报方式 · 有可复用的判断。

**不收：** 纯跑分截图 · 无法核实的"我朋友做的" · 只有一句"太强了"的转发 · 已删除或打不开的链接。

同一个案例如果只有演示视频、没有产出地址，会在条目里标 `视频`，不会写成 `可玩`。

**收录后会通知作者**：每条新条目都会去作者仓库开一条校对 issue，说明我们写了什么、数字取自哪里（默认「未复现」）、以及可以要求改措辞或下架。条目里不写作者没说过的话，被指出错误就当场改。

## 贡献 · Contributing

开 issue 或 PR，附：产出链接、模型版本、作者、日期、一句话说明"它解决了什么"。缺任何一项都会被要求补齐，不猜。

## 更新节奏 · Cadence

每周扫描一次新增产出：先跑 `python3 scripts/find-candidates.py`（宽范围搜 → 去重 → 剔掉已在库里的与不收的品类 → 按星数出表），人工复核后追加进 [项目库](catalog/02-projects.md)，更新顶部计数与日期；`scripts/check-counts.py` 拦计数漂移，`scripts/check-links.sh` 负责查失效链接（x.com / reddit 等有反爬的站点会跳过）。投稿走 [issue 表单](.github/ISSUE_TEMPLATE/submit-project.yml)。

## 许可 · License

文字内容 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；引用他人的项目、截图、视频版权归原作者，本仓库只做索引与转述。
