# 02 · 项目库

29 条：18 个案例 + 7 个"给模型做的工具与基建" + 4 条研究与测试，按"产出形态"分组。每条都给：做了什么、用了什么、链接、来源。
**编号按收录时间排，分组按产出形态**，所以个别组的编号不连续——顺手补进来的新条目不会让旧编号全体移位。
标 **6.3** 的是这一代；标 **6.x** 的是前代 Astra（6 / 6.2），放进来是因为方法仍然照搬得动。

---

## A. 评审台与小工具（模型顺手造出来的"判断器"）

这类产出往往不是你要求的，而是模型推断出"你拿到结果后要做什么"，然后先把那一步做成了工具。是最值得抄的一类。

### 1. MeTube — YouTube 选题盲测台 · 6.3

把候选标题/封面混进真实竞品的信息流，用"我会不会点"来做决策。

- 能打乱信息流、逐条换封面或标题、把选中的组合存下来并对比竞品。
- 作者没要过这个工具；模型从他"要做竞品调研"的意图推断出来。
- 价值：把"审美争论"变成"盲测点击"，可重复。
- EN: A fake YouTube feed that mixes your thumbnails with real competitors so you pick by click-intent, not taste.
- 来源：[Will Francis 实测](https://willfrancis.com/gpt-6-3-astra-review/)（2026-12-11）

### 2. ReelDrop — Mac 上的 YouTube 下载器 · 6.3

一句话要求"做个能存 MP4/MP3 的 Mac app"，约十分钟拿到可运行版本。

- 解决的是"第三方下载站不靠谱"的具体摩擦，不是泛泛的"写个工具"。
- EN: A throwaway native Mac app for saving YouTube video/audio, built in ~10 minutes.
- 来源：同上

### 3. 配音工作台 — 先录人声，动画回头对齐 · 6.3

原流程是"读稿对齐已有视频"，很别扭；改成**自由语速录音**，再让模型把动画与字幕对齐到你实际说出的时间点。

- 细节：讲"又过了 28 年"时，年轮计数的动画正好停在 28。
- 规模：用这套流程做了 10 条科学片 + 20 条艺术史片。
- EN: Record narration at your own pace; the model retimes animation and captions to what you actually said.
- 来源：同上

---

### 27. Academic Figure Generator — 论文段落 → 可编辑示意图 · 6.3

本地优先、双语的科研插图工作台：导入论文、挑出章节，由 `gpt-6-astra`（`max` 推理）把方法与监督路径落成具体的图像分区与标注，再产出**可编辑**的图——FigureSpec 加本地 SVG / PDF / draw.io 渲染，带导出历史，而不是一张位图。

- 为什么放这里：它把"画得像"换成了"结构可改"。科研图的返工点在改，不在第一稿。
- EN: Local-first research-figure workbench: Astra (max reasoning) turns method sections into patches, labels and supervision paths, then renders editable SVG/PDF/draw.io with export history.
- 来源：<https://github.com/Fanglei-Liu/Academic-Figure-Generator-OpenAI>（176★）

---

## B. 浏览器游戏与 3D 场景

### 4. Storm Passage — 3D 帆船 · 6.3

一句提示、约 18 分钟出一个可在浏览器玩的暴风雨帆船游戏。

- 最值得看的是**它怎么自测**：模拟跑完整条赛道，发现第三段的一个小舵误差会让人长时间顶风，于是挪了一个浮标和两块礁石；改完后 28 次试跑全部完赛。
- 这就是持续模式的正确用法：验收标准（能完赛）先于美术。
- EN: A browser sailing game where the model simulated 28 runs, found a course flaw, and fixed the layout.
- 来源：同上

### 5. Inside Music Studio — 把一首歌拆开飞进去 · 6.3

用 Demucs 把立体声拆成 6 轨，做成"地形"：每条山脊是一件乐器，往上拖就是推音量；另有 16 个采样垫可直接改节奏。

- 可玩：<https://inside-music.willfrancis.chatgpt.site/>
- EN: A song de-mixed into six terrain ridges you can fly through, plus 16 pads for remixing.
- 来源：同上

### 6. 织物实验室 filament — 可以"上手撕"的布料 · 6.2

中文案例。从"拉扯布料的小效果"长成互动游戏，难点在弹性、材质、人体模型。

- 试玩：<https://play.liyue.io/filament/>（抓取时返回 403，可能有防护，浏览器直开更稳）
- EN: A tearable-fabric interactive toy; elasticity, materials and body mesh were the hard parts.
- 来源：<https://x.com/liyue_ai/status/2126338898959958133>（2026-11-27）

### 7. Melee Royale — 25 年前的 GameCube 游戏改成 100 人网页大逃杀 · 6.x

把老游戏的角色与手感搬进 Three.js，做成浏览器里 100 人对战。

- 站点：<https://meleeroyale.com>
- EN: A 25-year-old GameCube fighter turned into a 100-player browser battle royale on Three.js.
- 来源：<https://x.com/neelmango/status/2099529789833113601>（2026-09-14）

### 8. 四驱车游戏 storm-race · 6.x

童年 IP《爆走兄弟》的可玩复刻，Three.js。作者说第一版浏览器构建就超出预期，拉到本地继续打磨。

- 试玩：<https://storm-race.vercel.app>
- EN: A playable Three.js tribute to a childhood racing anime.
- 来源：<https://x.com/BubuStd/status/2096587056755638553>（2026-09-06）

### 9. 单文件海洋生存游戏 · 6.2

Blender 做资产与模拟 → Three.js → 打包成**一个自包含 HTML**。风暴、疯狗浪都是实时演算，不是视频。

- EN: An ocean survival game shipped as one self-contained HTML file; Blender assets, live simulation.
- 来源：<https://x.com/TokenGremlin/status/2123973599488798865>（2026-11-21）

### 10. 3D 飞行游戏 + Hyper3D Rodin（MCP） · 6.x

把 Hyper3D Rodin 通过 MCP 直接接进 Codex，让模型自己生成 3D 模型并组装成完整游戏。

- 意义：**MCP 是"制造"的关键接口**——模型不只写代码，还能调外部生成器。
- EN: Wiring a 3D-asset generator into Codex over MCP so the model builds its own models.
- 来源：<https://x.com/alex_prompter/status/2101609011238060251>（2026-09-20）

### 25. One Shot 游戏两连测 — 保留原始 prompt 与 HTML · 6.x

两次 one-shot 出游戏，把 prompt 与产物（可跑的单文件 HTML + 源码）一起留在仓库里：一个半流体西瓜物理游戏，一个移动端 3D 单键飞行游戏（Xhigh，约 21 分钟出片）。

- 为什么放这里：案例库缺的正是"原始要求长什么样"，这里连 prompt 一起给了。
- EN: Two one-shot game builds with the original prompts kept alongside the runnable single-file HTML.
- 来源：<https://github.com/Ayi1337/gpt6-astra-one-shot-games>（60★）

---

## C. 音视频与多模态

### 11. 3D 足球回放 — 从电视转播重建 · 6.3

喂一段转播，要求"看清射门前那一下脚踝动作"。模型重建了 3D 场景：可暂停在触球瞬间、绕到另一侧转镜头，还自造了一个跟随球鞋的 **Footwork** 机位。

- 位置是从单机位画面估算的，不精确，但足够看清动作。
- EN: A 3D reconstruction of a TV football goal, with a boot-following camera invented by the model.
- 来源：Will Francis 实测

### 12. 网球回合 → 3D 轨迹（官方 demo） · 6.3

只给一个机位的 AI 生成网球视频，模型用**每次击球的声音**辅助推算球的 3D 飞行路径。

- 这条最能说明"原生音视频"的价值：声音不是配乐，是测量信号。
- EN: Official demo: racket-hit sounds used as measurement to recover a ball's 3D trajectory.
- 来源：[OpenAI 发布页](https://openai.com/index/introducing-gpt-6-3-astra/)

### 13. 英国 3D 天气地图 · 6.3

一句"做个英国天气网页"，得到可飞越苏格兰高地、倾斜地图看风过山脊、把预报往前后拨几小时的 3D 页面。

- EN: A flyable 3D weather map of Britain with wind over terrain and a scrubbable forecast.
- 来源：Will Francis 实测

### 14. 22 页 PowerPoint · 6.3

同一个"AI 泡沫"命题，每代模型都做一遍；这一版是作者拿到过最好看的：自己找了风格不常见但贴题的配图，并且把"图表出现前先让观众猜"的叙事节奏做进去了。

- EN: A 22-slide deck where the model sourced imagery and built the reveal-then-chart narrative itself.
- 来源：Will Francis 实测

---

## D. 硬件与制造

### 15. 对话设备原型 — 一周内出外壳/电路/界面 · 6.x

两位 OpenAI 成员用 Astra 做了一台"和 Codex 说话"的设备：外壳、电路板、界面、软件都由模型设计。

- 官方补充：**要能真的制造，还经过了好几轮评审。**
- EN: OpenAI staff designed an enclosure, PCB, UI and software for a Codex device in under a week.
- 来源：<https://x.com/OpenAI/status/2117692477947641954>（2026-11-03）

### 16. Sloop Studio — 给 60 美元的硬件合成器编程 · 6.3

一句话出第一版网页端音序器；把一段声音写进合成器空槽再读回，**71 个设置、16 步序列全部一致**。

- 可玩：<https://sloop-studio.willfrancis.chatgpt.site/everything-in-its-right-place>（Radiohead 三个合成器声部，无原曲采样）
- EN: A web editor for a $60 hardware synth; round-trip of 71 params and 16 steps matched exactly.
- 来源：Will Francis 实测

---

## E. 编码与推理压力测试

### 17. 周日填字游戏 — 8 个模型里第一 · 6.3

统一命题（21×21 电影主题填字）、三次机会、每次半小时、两位不知情的 AI 评委打分。Astra 以平均 **17.5/20** 险胜，两个并列第二是 17.33。

- 可玩：<https://a-letter-from-hollywood.pages.dev/>
- 说明：差距很小，别把它读成"碾压"。
- EN: First place out of eight models on a blind-judged 21×21 crossword, 17.5/20 vs 17.33.
- 来源：Will Francis 实测

### 18. 官方端到端三连 · 6.3

发布页拿三个产出当"以前做不到"的证据：一个货运追踪网站、一段水下场景动画、以及把那段动画变成**可玩的游戏**。

- EN: Official demos: a freight-tracking site, an underwater animation, and that animation turned playable.
- 来源：[OpenAI 发布页](https://openai.com/index/introducing-gpt-6-3-astra/)

---

## F. 给模型做的工具与基建（不是产出，是让别人用上它的东西）

前 18 条都是"拿模型做了什么"。这一组反过来：别人做的东西**让 Astra 更好用**——换壳、编排、接线、验真。
星数与日期取 2026-12-13，全部以仓库自身为准，不引二手转述。

### 19. FreeHand — 把 harness 砍到只剩一个 bash 工具 · 6.3

微软的 agent harness，立场写得很直白：预设流程对弱模型有用、对前沿模型是负担。它只留一个 bash 工具、约 200 词提示、上下文交给模型自己管，另配一个看上下文/成本/时间的表。

作者在五个基准上同时跑 GPT-6-astra 与 Claude Opus 5.5 做对照：平均分 **63.2%**（最高）、每任务成本 **$3.41**（最低）、归一化时间 **31.7 分钟**（最快）。

- 为什么放这里：它给的不是案例，而是"给 Astra 配什么样的壳"的一组对照数字，可以直接抄。
- EN: Microsoft's harness that strips presets down to one bash tool; benchmarks Astra against Opus 5.5 on five suites (63.2% mean, $3.41/task, 31.7 min).
- 来源：<https://github.com/microsoft/FreeHand>（11.1k★）

### 20. ldraw-nova — 把"做个乐高模型"做成一整条 agent 流水线 · 6.3

给 agent 一句模型想法，它规划、查零件、建、检查、导出 `ai-NAME.mpd`。每个阶段给耗时，每个视角给 `mosaic.png` 当视觉证据，`.mpd` 文件头带 `[AI-GENERATED]` 与 CC-BY-NC 声明。

零件检索不靠模型硬读库里几万个 `.dat`，而是走语义检索 + 重排（jev-rerank）。

- 为什么放这里：它示范了流水线里"每一步都要能自证"，比单次生成更像一件可交付的工具。
- EN: LEGO model pipeline for agents: plan → part search → build → xray evidence → `.mpd` with an AI-generated license header.
- 来源：<https://github.com/anteloc/ldraw-nova>（606★）

### 21. codex-astra-luna-orchestrator — Astra 当大脑，Luna 当手 · 6.x

一套 Codex profile 安装器：Astra（或 Sol）做根 agent 与评审，Luna 做 explorer / worker / researcher / tester 子 agent，最后回到根 agent 集成与验证。

- 为什么放这里：这是"贵模型只做决策、便宜模型干执行"的现成拓扑，不用自己搭。
- EN: Codex profiles where Astra or Sol orchestrates and reviews while Luna runs the subagents.
- 来源：<https://github.com/donvito/codex-astra-luna-orchestrator>（1.7k★）

### 22. codex-pooler — 团队共用一个 Codex 网关 · 6.x

自托管的 Codex 网关（Elixir），给团队、agent 和一堆客户端一个统一入口。

- 为什么放这里：多人多 agent 共用额度时，这是接线层；它不绑模型，把 Astra 接进来只是改配置。
- EN: Self-hosted Codex gateway for teams and agents; model-agnostic plumbing rather than a model-specific tool.
- 来源：<https://github.com/icoretech/codex-pooler>（248★）

### 23. ModelTrace — 先问一句"这真是那个模型吗" · 6.x

本地运行的主动归因工具：用三条长整数生成挑战取多视角指纹，在候选库里判家族和版本；库里没有的模型直接**拒绝归因**，不猜。

- 为什么放这里：以模型之名的东西越多，"这条到底是谁做的"就越需要能验的工具。
- EN: Local active attribution — long-integer generation challenges → fingerprint → family and version, and it refuses to guess for unknown models.
- 来源：<https://github.com/xqy2006/ModelTrace>（2.4k★）

### 24. Astra-Ares — 让任务自己决定"想多久" · 6.3

一个参考实现：跑 Codex 任务时，按当前任务动态调 Astra / Sol / Luna 的推理强度（reasoning effort），而不是全流程用一个档位。

- 为什么放这里：推理强度是最容易被忽略的成本开关；作者把它做成了任务中途可变的。
- 注意：作者自己标了 **experimental**，且它跑的是一个打了补丁的 Codex CLI，不是原版。
- EN: Experimental reference implementation that adapts reasoning effort for Astra, Sol and Luna while a Codex task runs; ships a patched Codex CLI.
- 来源：<https://github.com/miuuyy/Astra-Ares>（315★）

### 28. 若存 RuoCun — 一个用中文课教出来的 coding agent · 6.3

Python 写的终端 coding agent 参考实现，配 21 章中文课程。作者自测 Terminal-Bench 2.1 通过 **71/89（79.78%）**，与官方榜 Codex + GPT-6 Astra（xhigh，85.8%）差约 5 题；再把账算清：89 题成本按低峰价 ¥31.07、高峰 ¥62.15，约为 Astra 榜单总费用的 **0.52%–1.04%**。

- 为什么放这里：本库里少有的"能力差 6 个点、成本差两个数量级"的对照，而且两组数都写成可以复算的表。
- 注意：71/89 是**项目自测**不是榜单成绩，作者自己也这么标。
- EN: A Python terminal coding agent with a 21-chapter Chinese course; self-reported 71/89 on Terminal-Bench 2.1 versus Codex+Astra xhigh at 85.8%, at roughly 1% of that run's cost.
- 来源：<https://github.com/hmmgotit/RuoCun>（156★）

---

## G. 研究：把模型当被试

不是"做出一个东西"，而是拿 Astra 当实验对象，并且把代码、数据、失败都放出来——这类条目比 demo 更能说明能力边界。

### 26. RoboICL — 少样本学机器人操作 · 6.3

阿西莫夫式的"给几个例子就学"：让多模态模型在 RoboDojo 基准上做少样本机器人操作。据其 README，Open 类只用交互记忆、其他类别只给一条示范；论文 `arXiv:2609.34261`，项目页另放 929 条 rollout 供回看。

- 为什么放这里：这是本库第一条"评测他人能力"的条目，也是唯一给出大规模失败样本的地方。
- 注意：数字出自其自家项目页，我们没跑；"interaction memory alone" 的说法以论文为准（本页不转述未读过的正文）。
- EN: Few-shot robot manipulation with Astra on RoboDojo — interaction memory alone on Open, one demo elsewhere; 929 rollouts published.
- 来源：<https://github.com/Mosi-AI/RoboICL>（282★）
---

### 29. PyRUA-Lean — 让机器人 agent 少花 token 多拿成功率 · 6.3

PyRUA 系列里的一个方向：与其让模型"调用工具"，不如让它直接写代码操作机器人。README 的对照数字是成功率 **63.1% → 71.7%**，同时 **LLM 调用少 49%**、**输入 token 少 65%**、每解决一个 episode 便宜 **2.2×**（对照是同一个 planner、同样的原语、走工具调用）。

- 为什么放这里：这是"代码即动作"对"工具调用"的一次可量化比较，也是本库目前唯一把成功率、调用次数、成本三条同时给出的研究条目。
- 注意：数字出自作者 README 的图注与正文，未复现；与 26 号 RoboICL 同属具身方向，但一个比"少样本"、一个比"输出形态"。
- EN: Robot agents that act by writing code instead of calling tools: 63.1% → 71.7% success, 49% fewer LLM calls, 65% fewer input tokens, 2.2× cheaper per episode.
- 来源：<https://github.com/DAGroup-PKU/PyRUA-Lean>（433★）

## 从这 29 条里能抽出的规律

1. **验收标准比提示词长**：能自己收敛的案例，都在简报里带了可判定的完成条件（完赛、参数一致、点击率盲测）。
2. **"顺手造工具"是高频模式**：MeTube、配音台、评审台都是模型推断意图后的产物——所以要敢把"下一步"写进简报。
3. **外部生成器靠 MCP 接**：3D 资产、素材、数据源，走 MCP 比让模型手搓更稳。
4. **部署即成品**：Vercel / Pages / chatgpt.site 让"一句话到可访问"闭环，交付物是链接，不是截图。
5. **中文社区偏互动玩具**（织物、赛车），英文社区偏工作流工具（评审台、下载器、编排器）——两边互补。
6. **基建比产出更长寿**：F 组 5 个仓库里，两个已过千星、两个接近，而且都在回答"谁执行、谁付钱、是不是它"这三类问题——比单个 demo 更值得先做。
7. **保留原始 prompt 的仓库更容易被复述**：25 号连 prompt 一起留档，这种仓库别人转发时不用再替你补上下文。
8. **能算出「每题多少钱」的条目被引用得最多**：28 号把 89 题的成本算到 ¥31，29 号把每个 episode 便宜 2.2× 摆出来——上限之争最后都会落到账本上。
