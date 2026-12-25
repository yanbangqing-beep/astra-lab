# 02 · 项目库

48 条（33 个案例 + 10 个工具与基建 + 5 条研究与测试），按"产出形态"分组。每条都给：做了什么、为什么放这里、来源；能算数的都写清口径。
**编号按收录时间排，分组按产出形态**，所以个别组的编号不连续——顺手补进来的新条目不会让旧编号全体移位。
标 **6.3** 的是这一代；标 **6.x** 的是前代 Astra（6 / 6.2），放进来是因为方法仍然照搬得动。

> **读法：** 每条统一为「标题 → 一到两条要点 → `EN:` 一句英文 → `来源：`链接 → `许可：`（只在许可证确认时写）」。
> 数字默认是**作者自报、我们未复现**；只有写了"复测/已核对"的才是本仓库核过的。

---

<p align="center">
<a href="#a">A 评审台</a> · <a href="#b">B 游戏/3D</a> · <a href="#c">C 音视频</a> · <a href="#d">D 硬件</a> · <a href="#e">E 压力测试</a> · <a href="#f">F 工具与基建</a> · <a href="#g">G 研究</a><br>
<b>最新：</b><a href="#40-nano-code2video--nanolize--用公开模型复现gpt-ada-同款4k-代码视频--63">40 nanolize</a> · <a href="#43-blood-pico--用-blood-语言在树莓派-pico-rp2350-上写-game-boy-模拟器--63">43 blood-pico</a> · <a href="#44-tempu--让-codex默认-gpt-63-astra在时间线旁边做音乐--63">44 TEMPU</a> · <a href="#45-anime-train--gpt-63-astra-写的-33-秒动漫镜头镰仓踏切blender-52--63">45 Anime Train</a><br>
<a href="#41-astra-3d-studio--给编程-agent-的3d-工作室一句话需求--threejs--blender--unreal-镜头--63">41 astra-3d-studio</a> · <a href="#42-3d-studio-astra-63--让-blender-镜头变成灰模线框材质成片的分解动画--63">42 3D-Studio-Astra-6.3</a> · <a href="#46-blind-crest--头盔视角的-threejs-摩托车竞速--63">46 blind-crest</a> · <a href="#47-downhill--apple-silicon-原生单板滑雪游戏objective-c--metal--63">47 Downhill</a><br>
<a href="#48-aurora-5--atelier--持久模式整夜跑出的-webgl2-开放世界驾驶游戏--63">48 Aurora 5 · Atelier</a>
</p>

<details>
<summary><b>展开全部 48 条目录（手机上点这里）</b></summary>

| 组 | 条目 |
| --- | --- |
| [A · 评审台与小工具](#a) | [1 MeTube](#1-metube--youtube-选题盲测台--63) · [2 ReelDrop](#2-reeldrop--mac-上的-youtube-下载器--63) · [3 配音工作台](#3-配音工作台--先录人声动画回头对齐--63) · [27 Academic Figure Generator](#27-academic-figure-generator--论文段落--可编辑示意图--63) |
| [B · 浏览器游戏与 3D 场景](#b) | [4 Storm Passage](#4-storm-passage--3d-帆船--63) · [5 Inside Music Studio](#5-inside-music-studio--把一首歌拆开飞进去--63) · [6 filament](#6-织物实验室-filament--可以上手撕的布料--62) · [7 Melee Royale](#7-melee-royale--25-年前的-gamecube-游戏改成-100-人网页大逃杀--6x) · [8 storm-race](#8-四驱车游戏-storm-race--6x) · [9 海洋生存游戏](#9-单文件海洋生存游戏--62) · [10 3D 飞行游戏](#10-3d-飞行游戏--hyper3d-rodinmcp--6x) · [25 One Shot 两连测](#25-one-shot-游戏两连测--保留原始-prompt-与-html--6x) · [30 Gensokyo-3D](#30-gensokyo-3d--程序化生成的东方幻想乡33-区-2863-间室内--63) · [31 salmon-run](#31-salmon-run--一片三文鱼在-webgpu-里逆流而上--63) · [32 DUT-Modeling](#32-dut-modeling--24-小时持续模式从空场景重建大连理工凌水校区--63) · [33 astra-char-motion](#33-astra-char-motion--没有动捕和动画片段让机器人走路打拳--63) · [46 blind-crest](#46-blind-crest--头盔视角的-threejs-摩托车竞速--63) · [47 Downhill](#47-downhill--apple-silicon-原生单板滑雪游戏objective-c--metal--63) |
| [C · 音视频与多模态](#c) | [11 3D 足球回放](#11-3d-足球回放--从电视转播重建--63) · [12 网球 3D 轨迹](#12-网球回合--3d-轨迹官方-demo--63) · [13 英国 3D 天气地图](#13-英国-3d-天气地图--63) · [14 22 页 PowerPoint](#14-22-页-powerpoint--63) · [34 Liar Liar](#34-liar-liar--逐帧对手势和嘴上说的对不上--63) · [40 nanolize](#40-nano-code2video--nanolize--用公开模型复现gpt-ada-同款4k-代码视频--63) · [44 TEMPU](#44-tempu--让-codex默认-gpt-63-astra在时间线旁边做音乐--63) · [45 Anime Train](#45-anime-train--gpt-63-astra-写的-33-秒动漫镜头镰仓踏切blender-52--63) · [48 Aurora 5](#48-aurora-5--atelier--持久模式整夜跑出的-webgl2-开放世界驾驶游戏--63) · [41 astra-3d-studio](#41-astra-3d-studio--给编程-agent-的3d-工作室一句话需求--threejs--blender--unreal-镜头--63) · [42 3D-Studio-Astra-6.3](#42-3d-studio-astra-63--让-blender-镜头变成灰模线框材质成片的分解动画--63) |
| [D · 硬件与制造](#d) | [15 对话设备原型](#15-对话设备原型--一周内出外壳电路界面--6x) · [16 Sloop Studio](#16-sloop-studio--给-60-美元的硬件合成器编程--63) · [35 BarkLM](#35-barklm--树莓派-5-上-18-ms-听狗叫再让-astra-猜它要什么--63) · [43 blood-pico](#43-blood-pico--用-blood-语言在树莓派-pico-rp2350-上写-game-boy-模拟器--63) |
| [E · 编码与推理压力测试](#e) | [17 周日填字游戏](#17-周日填字游戏--8-个模型里第一--63) · [18 官方端到端三连](#18-官方端到端三连--63) |
| [F · 给模型做的工具与基建](#f-给模型做的工具与基建不是产出是让别人用上它的东西) | [19 FreeHand](#19-freehand--把-harness-砍到只剩一个-bash-工具--63) · [20 ldraw-nova](#20-ldraw-nova--把做个乐高模型做成一整条-agent-流水线--63) · [21 codex-astra-luna-orchestrator](#21-codex-astra-luna-orchestrator--astra-当大脑luna-当手--6x) · [22 codex-pooler](#22-codex-pooler--团队共用一个-codex-网关--6x) · [23 ModelTrace](#23-modeltrace--先问一句这真是那个模型吗--6x) · [24 Astra-Ares](#24-astra-ares--让任务自己决定想多久--63) · [28 若存 RuoCun](#28-若存-ruocun--一个用中文课教出来的-coding-agent--63) · [36 101-percent-of-astra-6.3](#36-101-percent-of-astra-63--16-个-agent-skills-给-astra-换一套工作习惯--63) · [37 astra-lint](#37-astra-lint--在-astra-读-agentsmd-之前先给规则做体检--63) · [38 unity-codex-astra-games](#38-unity-codex-astra-games--让-codex-真去看-unity-的-game-视图--63) |
| [G · 研究](#g) | [26 RoboICL](#26-roboicl--少样本学机器人操作--63) · [29 PyRUA-Lean](#29-pyrua-lean--让机器人-agent-少花-token-多拿成功率--63) · [39 awesome-astra-side-channel](#39-awesome-astra-side-channel--90-条侧信道动手测试笔杆按键声反光唇读--63) |

</details>

<a id="a"></a>

## A. 评审台与小工具（模型顺手造出来的"判断器"）

这类产出往往不是你要求的，而是模型推断出"你拿到结果后要做什么"，然后先把那一步做成了工具。是最值得抄的一类。

### 1. MeTube — YouTube 选题盲测台 · 6.3

把候选标题/封面混进真实竞品的信息流，用"我会不会点"来做决策。为什么放这里：**没被要求过**，是模型从"要做竞品调研"的意图里推断出来、先把判断做成了工具。

- 能打乱信息流、逐条换封面或标题、把选中的组合存下来并对比竞品。
- 价值：把"审美争论"变成"盲测点击"，可重复。
- EN: A fake YouTube feed that mixes your thumbnails with real competitors so you pick by click-intent, not taste.
- 来源：[Will Francis 实测](https://willfrancis.com/gpt-6-3-astra-review/)（2026-12-11）

### 2. ReelDrop — Mac 上的 YouTube 下载器 · 6.3

一句话要求"做个能存 MP4/MP3 的 Mac app"，约十分钟拿到可运行版本。为什么放这里：解决的是"第三方下载站不靠谱"的具体摩擦，不是泛泛的"写个工具"。

- EN: A throwaway native Mac app for saving YouTube video/audio, built in ~10 minutes.
- 来源：同上（[Will Francis 实测](https://willfrancis.com/gpt-6-3-astra-review/)，2026-12-11）

### 3. 配音工作台 — 先录人声，动画回头对齐 · 6.3

原流程是"读稿对齐已有视频"，很别扭；改成**自由语速录音**，再让模型把动画与字幕对齐到你实际说出的时间点。为什么放这里：把"按稿分配时长"翻转成"以实际语速为准"，正是原生音视频输入最顺手的一类活。

- 细节：讲"又过了 28 年"时，年轮计数的动画正好停在 28。
- 规模：用这套流程做了 10 条科学片 + 20 条艺术史片。
- EN: Record narration at your own pace; the model retimes animation and captions to what you actually said.
- 来源：同上（[Will Francis 实测](https://willfrancis.com/gpt-6-3-astra-review/)，2026-12-11）

### 27. Academic Figure Generator — 论文段落 → 可编辑示意图 · 6.3

本地优先、双语的科研插图工作台：导入论文、挑出章节，由 `gpt-6-astra`（`max` 推理）把方法与监督路径落成具体的图像分区与标注，再产出**可编辑**的图——FigureSpec 加本地 SVG / PDF / draw.io 渲染，带导出历史，而不是一张位图。

- 为什么放这里：它把"画得像"换成了"结构可改"。科研图的返工点在改，不在第一稿。
- EN: Local-first research-figure workbench: Astra (max reasoning) turns method sections into patches, labels and supervision paths, then renders editable SVG/PDF/draw.io with export history.
- 来源：<https://github.com/Fanglei-Liu/Academic-Figure-Generator-OpenAI>（176★，2026-12-13 时点）

---

<a id="b"></a>

## B. 浏览器游戏与 3D 场景

### 4. Storm Passage — 3D 帆船 · 6.3

一句提示、约 18 分钟出一个可在浏览器玩的暴风雨帆船游戏。为什么放这里：**最值得看的是它怎么自测**——验收标准（能完赛）先于美术。

- 模拟跑完整条赛道，发现第三段的一个小舵误差会让人长时间顶风，于是挪了一个浮标和两块礁石；改完后 28 次试跑全部完赛。
- EN: A browser sailing game where the model simulated 28 runs, found a course flaw, and fixed the layout.
- 来源：同上（[Will Francis 实测](https://willfrancis.com/gpt-6-3-astra-review/)，2026-12-11）

### 5. Inside Music Studio — 把一首歌拆开飞进去 · 6.3

用 Demucs 把立体声拆成 6 轨，做成"地形"：每条山脊是一件乐器，往上拖就是推音量；另有 16 个采样垫可直接改节奏。为什么放这里：把音频理解做成了可飞进去的 3D 场景。

- 可玩：inside-music.willfrancis.chatgpt.site（2026-12-20 复测 SSL 握手失败、无法连接，疑已下线；实测记录见来源文章）
- EN: A song de-mixed into six terrain ridges you can fly through, plus 16 pads for remixing.
- 来源：同上（[Will Francis 实测](https://willfrancis.com/gpt-6-3-astra-review/)，2026-12-11）

### 6. 织物实验室 filament — 可以"上手撕"的布料 · 6.2

中文案例。从"拉扯布料的小效果"长成互动游戏，难点在弹性、材质、人体模型。为什么放这里：中文社区少见的"玩具型"产出，玩法本身就是技术点。

- 试玩：<https://play.liyue.io/filament/>（抓取时返回 403，可能有防护，浏览器直开更稳）
- EN: A tearable-fabric interactive toy; elasticity, materials and body mesh were the hard parts.
- 来源：<https://x.com/liyue_ai/status/2126338898959958133>（2026-11-27）

### 7. Melee Royale — 25 年前的 GameCube 游戏改成 100 人网页大逃杀 · 6.x

把老游戏的角色与手感搬进 Three.js，做成浏览器里 100 人对战。为什么放这里：老 IP 的手感拆解与"机制致敬"的样本。

- 站点：<https://meleeroyale.com>
- EN: A 25-year-old GameCube fighter turned into a 100-player browser battle royale on Three.js.
- 来源：<https://x.com/neelmango/status/2099529789833113601>（2026-09-14）

### 8. 四驱车游戏 storm-race · 6.x

童年 IP《爆走兄弟》的可玩复刻，Three.js。为什么放这里：作者说第一版浏览器构建就超出预期，拉到本地继续打磨。

- 试玩：<https://storm-race.vercel.app>
- EN: A playable Three.js tribute to a childhood racing anime.
- 来源：<https://x.com/BubuStd/status/2096587056755638553>（2026-09-06）

### 9. 单文件海洋生存游戏 · 6.2

Blender 做资产与模拟 → Three.js → 打包成**一个自包含 HTML**。为什么放这里：风暴、疯狗浪都是实时演算，不是视频。

- EN: An ocean survival game shipped as one self-contained HTML file; Blender assets, live simulation.
- 来源：<https://x.com/TokenGremlin/status/2123973599488798865>（2026-11-21）

### 10. 3D 飞行游戏 + Hyper3D Rodin（MCP） · 6.x

把 Hyper3D Rodin 通过 MCP 直接接进 Codex，让模型自己生成 3D 模型并组装成完整游戏。意义：**MCP 是"制造"的关键接口**——模型不只写代码，还能调外部生成器。

- EN: Wiring a 3D-asset generator into Codex over MCP so the model builds its own models.
- 来源：<https://x.com/alex_prompter/status/2101609011238060251>（2026-09-20）

### 25. One Shot 游戏两连测 — 保留原始 prompt 与 HTML · 6.x

两次 one-shot 出游戏，把 prompt 与产物（可跑的单文件 HTML + 源码）一起留在仓库里：一个半流体西瓜物理游戏，一个移动端 3D 单键飞行游戏（Xhigh，约 21 分钟出片）。为什么放这里：案例库缺的正是"原始要求长什么样"，这里连 prompt 一起给了。

- EN: Two one-shot game builds with the original prompts kept alongside the runnable single-file HTML.
- 来源：<https://github.com/Ayi1337/gpt6-astra-one-shot-games>（60★，2026-12-13 时点）

### 30. Gensokyo-3D — 程序化生成的东方幻想乡，33 区 2,863 间室内 · 6.3

GPT-6.3 Astra 写出全部程序化建模脚本、C++/D3D11 实时漫游引擎和 76 个镜头的运镜代码，把"东方 Project 风格的幻想乡"做成能走进去的世界：33 处区域无缝连通、2,863 间室内可开门看门牌（旧都 1917 / 畜生界 224 / 人里 199 / 妖怪之山 122 / 红魔馆 103）。

- 产出：4K 短片《花落之前》3 分 20 秒（Cycles 离线渲染）；Windows 漫游版 4.6 MB 启动器 + 10.6 GiB 8 个 pak，需 37 GiB 磁盘、首次解包 3–5 分钟，无签名会弹 Windows 保护提示。
- 为什么放这里：环境搭建也是"程序化 + 验收"路线的完整公开工程——35 个 Blender 5.2.1 工程包、贴图改 Poly Haven CC0，键位表（T 步行 1.66 m/s、L 门牌簿、Tab 33 区、N→B 25 对结界、F 四档画质）都写明了。
- 注意：作者 X @jinrui_chen1、B 站 ClayChallen；制作链路是"先生成概念图定调，再让模型写脚本"。
- EN: A procedurally generated Touhou-style world: 33 seamless regions and 2,863 enterable rooms built from modeling scripts, a D3D11 walkthrough engine, and 76 camera moves written by the model, plus a 3:20 4K film rendered in Cycles.
- 来源：<https://github.com/Chaotic-Pendulum/Gensokyo-3D>（100★，2026-12-20 时点）
- 许可：MIT
- 短片：<https://github.com/Chaotic-Pendulum/Gensokyo-3D/releases/tag/film-4k-v1.0>

### 31. salmon-run — 一片三文鱼在 WebGPU 里逆流而上 · 6.3

WebGPU 浏览器游戏：你是一片三文鱼，WASD / Shift / E / Space 操作，质量档 G，30 秒短片在 `/film.html`，单文件 HTML 下载后 `python3 serve.py` 本地跑。为什么放这里：成本账最清楚——作者在 Codex 里开发，约 **$193** 的 API 价、**98.73%** 输入 token 命中缓存（不含短片），把"持续模式到底多烧钱"变成可复算的数。

- EN: A WebGPU browser game where you are a salmon slice; the author reports about $193 in API cost with 98.73% of input tokens served from cache.
- 来源：<https://github.com/petergpt/salmon-run>（35★，2026-12-20 时点）
- 许可：MIT
- 可玩：<https://salmon.petergostev.chatgpt.site/>

### 32. DUT-Modeling — 24 小时持续模式，从空场景重建大连理工凌水校区 · 6.3

2026-12-12 起在 Codex 持续模式里跑约 24 小时，从空 Blender 场景重建大连理工大学凌水主校区：907 MB 工程、22,527,472 面、20,476 个物件，Apple M5 10 核 GPU 上总装 85 秒，三个场景共享物件、35 镜头 5,400 帧。

- 为什么放这里：数据来源写得很直——地图用 OSM、高程用 Terrain Tiles zoom 13、建筑用校方公开照片与图纸；Blender 4.5.9 LTS。是"给足验收与时间，持续模式能把一个场景做到什么程度"的对照点。
- EN: About 24 hours of Persistent mode rebuilt a full university campus in Blender: 907 MB, 22.5M faces, 20,476 objects, assembled in 85 seconds on an M5.
- 来源：<https://github.com/ruihong1109-ctrl/DUT-Modeling>（16★，2026-12-20 时点）
- 许可：代码 MIT / 模型与渲染 CC BY 4.0
- 正片：<https://www.bilibili.com/video/BV15pCQzhEzy/>（作者「卑微小宏」；宣传片 BV1xoCUz6E51）

### 33. astra-char-motion — 没有动捕和动画片段，让机器人走路打拳 · 6.3

Unity 6000.7.0f1 实验：两次 `gpt-6.3-astra` xhigh session 写出 C# 控制器与全身程序化动作。`RobotController.cs` 用 CharacterController 按实际位移推进步态周期（撞墙脚就停），`RobotPose.cs` 每帧算姿态，腿用解析两骨 IK，髋/肩/臂错时，起跳由步相决定哪条腿在前。

- 为什么放这里：README 保留了三次 review 的迭代 prompt（日文原意），能看到"哪里不像人"是怎么一轮轮被指出来的。
- 注意：仓库**没有许可证文件**，转载或复用前先问作者。
- EN: Two xhigh sessions wrote a Unity controller and full-body procedural motion with no mocap or clips; the README keeps the three review prompts that drove the iteration.
- 来源：<https://github.com/keijiro/astra-char-motion>（11★，2026-12-20 时点）

### 46. blind-crest — 头盔视角的 Three.js 摩托车竞速 · 6.3

原创建模的 1.87 km 公路赛道（灵感来自曼岛 TT）：No.27 / No.8 / No.64 三车滚动发车，起步 223 km/h、约 29 秒跑完，头盔机位跟车。为什么放这里：原生游戏做的是一套整的——180 Hz 物理 + 插值、AI 对手自选线/刹车点/超车侧、WebAudio 合成四缸声与风噪、键盘/手柄/触屏三套输入都齐了。

- 技术点：Three.js r188 + WebGL 2，两档级联阴影 + HDR，自定义路面 / 水 / 轮子 shader；`npm test` / `npm run build`，贴图与 HDR 来自 Poly Haven（CC0）。
- **模型归属注意**：仓库 README / AGENTS.md 等全树扫描**无 Astra 字样**，归属仅见作者本人 X 帖（"Built with @threejs r188 and GPT-6.3 Astra"），**未独立核实**。
- EN: A helmet-camera Three.js motorcycle racer on an original 1.87 km course, with 180 Hz physics and synthesized audio; Astra attribution rests only on the author's X post (no mention in the repo, not independently verified).
- 来源：<https://github.com/zavrenn/blind-crest>（25★，2026-12-25 时点）
- 许可：MIT
- 可玩：<https://blind-crest.zavrenn.workers.dev/>
- 作者一手帖：<https://x.com/zavrenn/status/2135122006789988602>（Mohamed，2026-12-22 05:15 UTC）

### 47. Downhill — Apple silicon 原生单板滑雪游戏，Objective-C++ / Metal · 6.3

Ethan（同 44 号 TEMPU 作者）的原生 macOS 单板滑雪游戏：从 Halden East Face 坡顶一路滑下，586 米落差 / 1.42 km / 21 门，约 1 分多钟完赛；目标 60 fps 1080p。为什么放这里：不靠 Unity / Unreal / Blender，渲染器直接用 Objective-C++ 写 Metal，是一份"引擎也要从零写"的原生游戏样本。

- 技术点：`src/Renderer.h`（Metal）、`Shaders.metal`、`Game.mm`、`Sim.h`（120 Hz 物理）、`Replay.h`（保留最近 12 秒姿态做四角度回放），MP4 1080p30 导出 16:9 与 9:16；`./scripts/build.sh`、`scripts/test.sh`，离线运行，手柄震动。
- **模型归属注意**：README 未提任何模型；分工出自 X 上第三方 @AIVideoGaming 的转述并引用作者 Ethan 的 Reddit 帖——**Opus 5.6 建实时 3D 渲染器，Astra 6.3 做性能、集成与测试**，未独立核实。
- EN: A native Apple-silicon snowboarding game in Objective-C++ and Metal (586 m drop, 1.42 km, 21 gates, 60 fps at 1080p); per a third-party X post quoting the author's Reddit thread, Opus 5.6 built the renderer and Astra 6.3 handled performance, integration and testing — the README itself names no model.
- 来源：<https://github.com/ethanplusai/downhill>（22★，2026-12-25 时点）
- 许可：MIT
- 转述帖：<https://x.com/AIVideoGaming/status/2136205285693788647>（AI Gaming，2026-12-24/25）

---

<a id="c"></a>

## C. 音视频与多模态

### 11. 3D 足球回放 — 从电视转播重建 · 6.3

喂一段转播，要求"看清射门前那一下脚踝动作"。模型重建了 3D 场景：可暂停在触球瞬间、绕到另一侧转镜头，还自造了一个跟随球鞋的 **Footwork** 机位。为什么放这里：原生音视频输入做"测量"而不是"描述"的典型。

- 位置是从单机位画面估算的，不精确，但足够看清动作。
- EN: A 3D reconstruction of a TV football goal, with a boot-following camera invented by the model.
- 来源：[Will Francis 实测](https://willfrancis.com/gpt-6-3-astra-review/)（2026-12-11）

### 12. 网球回合 → 3D 轨迹（官方 demo） · 6.3

只给一个机位的 AI 生成网球视频，模型用**每次击球的声音**辅助推算球的 3D 飞行路径。这条最能说明"原生音视频"的价值：声音不是配乐，是测量信号。

- EN: Official demo: racket-hit sounds used as measurement to recover a ball's 3D trajectory.
- 来源：[OpenAI 发布页](https://openai.com/index/introducing-gpt-6-3-astra/)

### 13. 英国 3D 天气地图 · 6.3

一句"做个英国天气网页"，得到可飞越苏格兰高地、倾斜地图看风过山脊、把预报往前后拨几小时的 3D 页面。为什么放这里：一句话就能启动的"数据 + 3D + 交互"网页，交付物是链接。

- EN: A flyable 3D weather map of Britain with wind over terrain and a scrubbable forecast.
- 来源：[Will Francis 实测](https://willfrancis.com/gpt-6-3-astra-review/)（2026-12-11）

### 14. 22 页 PowerPoint · 6.3

同一个"AI 泡沫"命题，每代模型都做一遍；这一版是作者拿到过最好看的：自己找了风格不常见但贴题的配图，并且把"图表出现前先让观众猜"的叙事节奏做进去了。为什么放这里：非代码产出里最能看出"设计判断"的一条。

- EN: A 22-slide deck where the model sourced imagery and built the reveal-then-chart narrative itself.
- 来源：[Will Francis 实测](https://willfrancis.com/gpt-6-3-astra-review/)（2026-12-11）

### 34. Liar Liar — 逐帧对"手势和嘴上说的对不上" · 6.3

本地跑的视频审讯工具：给 YouTube 链接或上传 ≤2 GB / 2 小时视频，逐帧看手势、视线与话语是否一致；Local-first 的 Node 22.12+ / uv / FFmpeg / Praat / Deno 管线，32 秒样例，不设 `OPENAI_API_KEY` 时只做本地测量。

- Tells 分五类：Mismatch（摇头附和）、In sync、Gaze shifts、Steady gaze、Blinks；另有"Spot the tell"小游戏与按人分组的 Focus。为什么放这里：把"音视频原生理解"写成了可本地复跑的测量工具，而不是演示片段。
- 注意：具体哪一步调了模型以 README 为准；API 只是可选通道，不设 key 时只做本地测量。
- EN: A local-first video review tool that flags frame-by-frame mismatches between gestures and speech; OpenAI API is optional and only used for the fallback pass.
- 来源：<https://github.com/Vheissu/liarliar>（5★，2026-12-20 时点）

### 40. nano-code2video / nanolize — 用公开模型复现"GPT-Ada 同款"4K 代码→视频 · 6.3

NVlabs 的 Code2Video 智能体框架（`nano-code2video`）：多智能体分工，写 Blender Python 建场景、比镜头、调渲染，把一篇文字的 brief 变成整部片子（`apollo_11.md` → `apollo_11.mp4`）。为什么放这里：它把"代码生成 3D 影片"从单次生成变成了有评审、有账本的流水线——结果、修订与人工干预都写在仓库里，是下一种产出的样板。

- **Rally in the Rain（2026-12-25 作者发布，复现 GPT-Ada 发布会上的拉力赛场景）**：单镜 40 秒、960 帧、3840×2160；作者帖与 README 表：**515 个 agent 会话、6,281 M token、$4,518.60、33 小时**；同表 GPU 工时 **731.30**（含等待与分配），`RESULTS.md` 另给渲染 91.33 GPU 小时。数字均为作者自报、未复现。
- **是混合模型 harness，Astra 并非独家**：`RESULTS.md` 写该片 settings 为 authors Claude（`claude-fable-5-2`，xhigh），其余席位 Codex `gpt-6.3-astra`（effort 未记录）；共 553 个会话（306 Claude / 247 Codex），47 个同时在线。`RESULTS.md` 的 17 次开发 run 用 Codex `gpt-6.3-astra`（ultra）做作者、Codex/Claude 混合做评委与评审；`QUICKSTART.md` 写明实测 run 用的两个模型是 `gpt-6.3-astra` 与 `claude-fable-5-2`。
- **手工作业不能省**：`RESULTS.md` 列了 2 次人工挂起（477 + 25 分钟）、3 次停止，`4-shots` 阶段手动重跑两次，45 与 41 个文件的场景集两次手动修正，pool 停启 3 次，开 farm gate 一次；还有一版 scheduler 之外的第二版 master。仓库外还需要另找资产，**单靠仓库不能复现**。
- 管线：Python 驱动 Blender 4.5 LTS Cycles，Linux / Python 3.11，Slurm 集群；`python3 rally.py check/assets/simulate/build/inspect` 等离线路径可先跑通再跑模型。同仓还有 apollo-11 / black-hole / space-elevator / watchmaker 等分支。
- EN: NVlabs' Code2Video agent harness turns a written brief into a rendered Blender film; its "Rally in the Rain" 4K single shot is a mixed-model production (Claude authors, Codex gpt-6.3-astra seats, 553 sessions) with heavy manual intervention — numbers are author-reported and not reproduced.
- 来源：<https://github.com/NVlabs/nanolize>（约 2.6k★，2026-12-25 时点）
- 许可：Apache-2.0（main 的 LICENSE；`code2video-rally` 分支自身没有 LICENSE 文件，沿用主许可）
- 代码：<https://github.com/NVlabs/nanolize/tree/code2video-rally> · 互动左右对比：<https://nanolize.github.io/nanolize-rally/>
- 作者一手帖：<https://x.com/yukangchen_/status/2136144236978610311>（Yukang Chen，2026-12-25 00:57 UTC）

### 44. TEMPU — 让 Codex（默认 GPT-6.3 Astra）在时间线旁边做音乐 · 6.3

Ethan 写的开源 Mac DAW：把 AI 对话放到编排时间线旁边，让 Codex / Claude Code / 本地 Ollama 调出 bass line、把一段歌"逆向"成可编辑的多轨（"Since GPT 6.3 Astra is so good at making music I built an open-source DAW it can work in"）。为什么放这里：这是本库第一件"模型直接为它造的工具"——Astra 擅长做音乐，作者就先把能接住它的工作台开源出来。

- README 证据：`Codex starts with GPT-6.3 Astra and lists models from its local catalog`；也可接 Claude Code 或本地 Ollama（qwen3:8b），Codex 之外的链路都写明了，**模型不是硬绑**。
- 看点：哼唱/语音备忘录（≤30 秒）转 MIDI 草稿、MIDI 键盘、录音 + "hard tune" 调音、多轨 Arrange / Perform、Studio Link 本地 agent 协议（token 级 pin + 分享 mix）、可选 Google Lyria 4 音频生成（每日 0–100 次配额）；带 `Tests/check.sh` 与 GitHub Actions。
- 许可与商业：**源码 MIT 免费，官方 Mac 下载是 $29 lifetime（Voyage Studios LLC）**——这套"MIT 源码 + 付费安装包"的二元要分清。
- EN: An open-source macOS DAW by Ethan that puts an agent chat beside the timeline: Codex starts with GPT-6.3 Astra, Claude Code and local Ollama also work; hum-to-MIDI, MIDI keys, hard-tune recording, multitrack arranging, Studio Link local agent protocol and optional Google Lyria 4 generation.
- 来源：<https://github.com/ethanplusai/tempu>（187★，2026-12-25 时点）
- 许可：MIT（源码；官方下载版为 $29 终身）
- 作者一手帖：<https://x.com/ethanplusai/status/2133188141305733564>（Ethan，2026-12-16 21:11 UTC）

### 45. Anime Train — GPT-6.3 Astra 写的 33 秒动漫镜头（镰仓踏切，Blender 5.2） · 6.3

EZ（GitHub noircpu / X @EZheng66099）把整场"镰仓高校前踏切"的动漫场景开源：33 秒成片、1920×1080 / 24 fps / 720 帧（30 秒无缝循环）、**1,866 个对象 / 130 万三角 / 5 机位**；`src/` 里 **7,315 行 Python** 就是 Astra 在 Voyager 里按作者笔记写的。为什么放这里：和 40 号 NVlabs 同属"代码 → Blender 影片"，但这是**单作者、单场景、把迭代过程也放出来**的那一版——24 个渲染版本（1–23 + 2b，12-19 09:44 至 12-20 15:57）、8 张 RTX PRO 6000 云 GPU 约 4.2 秒/帧/GPU、Blender 文件 152 MB 在 Releases。

- 2D 感怎么来的：光反弹设为 0（物体互不照亮）、平涂 + 暖层，再由 `src/finish.py` 逐帧描线；Cycles 96 采样，2880×1620 渲染后缩小。
- **模型分工写清**：场景代码是 Astra；两个人物不在 Blender 场景里（Krea 3 出图 + Seedance 2.6 做动画），幕后片是 Claude Opus 5.6 补渲染与剪辑。
- 许可（分三层）：`src/` 代码 **MIT**；Blender 文件 / 循环 / 静帧 **CC BY 4.0**；两部无声片 "here to watch and are not under either license"（只可看，不可再用）。
- EN: A 33-second anime scene at a Kamakura railway crossing built in Blender 5.2; GPT-6.3 Astra wrote the 7,315 lines of Python that build it (1,866 objects, 1.3M triangles, 5 cameras, 24 rendered versions); characters come from Krea 3 + Seedance 2.6, the behind-the-scenes film from Claude Opus 5.6; code MIT / Blender file and stills CC BY 4.0 / silent films watch-only.
- 来源：<https://github.com/noircpu/anime-train>（54★，2026-12-25 时点；默认分支 `release`）
- 许可：`src/` MIT；Blender 文件/循环/静帧 CC BY 4.0；两部无声片仅可观看
- 作者一手帖：<https://x.com/EZheng66099/status/2135376971337224628>（EZ，2026-12-22 22:08 UTC）

### 48. Aurora 5 · Atelier — 持久模式整夜跑出的 WebGL2 开放世界驾驶游戏 · 6.3

sad albert 的原创海岸驾驶游戏：14 条连通道路、12.17 km 中心线（Porto Rosa / Spirale / Costa di Sole / Atelier 等），Vela S/R 车身有 shape key 驾驶舱变形 shader，合成引擎声从怠速随车到断油。为什么放这里：作者 X 帖说 **GPT-6.3 Astra 在持久模式下在笔记本上跑了一整夜（约 7 小时）**，醒来就是一款《极限竞速：地平线》风格的赛车游戏——"给足时间、持续模式能长成什么样"的又一个对照点。

- 看点：WebGL 2 桌面浏览器可玩（在线 + 离线单 HTML 在 Releases v5.1.0）；两段影片（32.5 秒蒙太奇 + 实时 Spirale 跳跃）；Photo 光照 pass（反射体素 256 px 每面采集，`Photo.html` 可拖五场景对比）；作者自测 Intel UHD 短测在 Photo 自适应下平均 41.92–57.06 FPS。
- **模型归属注意**：README 只写 "built with OpenAI Codex"，未提模型名；**Astra 6.3 + 持久模式来自作者 X 帖**（12-17 帖引用了 12-12 原帖），未独立核实。
- EN: A WebGL 2 coastal driving game with 14 connected roads (12.17 km), deformable car shaders, synthesized engine audio and two films; the author's X post says GPT-6.3 Astra built it in Persistent mode (~7 hours overnight), while the README only names OpenAI Codex.
- 来源：<https://github.com/thefuturrjfhejh/aurora-atelier>（2★，2026-12-25 时点）
- 许可：**仓库无 LICENSE 文件**，复用前先问作者。
- 可玩：<https://thefuturrjfhejh.github.io/aurora-atelier/Aurora.html>（离线单 HTML 见 Releases v5.1.0）
- 作者一手帖：<https://x.com/SadAlbert10/status/2133264841557324229>（Sad Albert，2026-12-17 02:15 UTC；帖中引用其 12-12 原帖）

### 41. astra-3d-studio — 给编程 agent 的"3D 工作室"：一句话需求 → Three.js / Blender / Unreal 镜头 · 6.3

0xCodez 的可本地跑的 agent 工作台：一句话需求 → 三个引擎之一（Three.js / Blender / Unreal Engine）的镜头，配 15 个视觉 study（来自 3 部短片：Skyfleet、Jade Passage、Twenty Worlds，34 张图、3 段有声短片、4 个可下载 GLB 及浏览器内查看器）。为什么放这里：它把"怎么给编程 agent 派 3D 活"写成了可安装的目录（AGENTS.md、角色 prompts、brief 生成器），不是一段演示。

- 用法：`npm run brief -- "…" --slug <名>` 复制场景模板到 `work/<slug>/` 生成 `BRIEF.md`（**不调 LLM**），交给 coding agent；`npm run study` 按关键词打包选定 study（PDF + 图 + 代码）；`npm run models` 把 4 个 GLB 打成离线查看器。demo：<https://0xcodez.github.io/astra-3d-studio/>
- 看点：每个 study 都有 Clay / Wireframe / Final 三遍对照（同一相机同一帧），可判断"形状"与"材质"各自的问题；50 工具清单注明是**参考目录，可选，与安装分离**，Three.js 之外 Blender/Unreal 各走独立 adapter。
- **模型归属：混合团队，不是全 Astra**。README 团队角色表："Construction：GPT-6.3 Astra Persistent · lead modeller——Designs and builds all visible models including complex Blender geometry"；`studio/astra-task.md` 写 "Use GPT-6.3 Astra Persistent … for all modelling"；但同时 README 与 `studio/atlas/CREDITS.md` 写明：Opus 5.5 做了早期 Atlas，Opus 5.6 按其方向实现修订几何，Astra 组装最终镜头；研究、评审由 Fable 5.2 / Opus 5.6 做。
- 同源提示：同作者的下一篇 `0xDipper` 的 3D-Studio-Astra-6.3（本库 42 号）与 `DipperPol` 的 Whitevale 视频是同一工作流的衍生，不重复收录。
- EN: An agent-ready 3D workshop from 0xCodez: one-sentence briefs become Three.js, Blender or Unreal shots, with 15 visual studies (34 images, three sound clips, four GLBs) and clay/wireframe/final comparison passes; Astra is the lead modeller, while Opus 5.5/5.6 built early and revised geometry and Fable 5.2 reviews.
- 来源：<https://github.com/0xCodez/astra-3d-studio>（228★，2026-12-25 时点）
- 许可：**仓库无 LICENSE 文件**（GitHub license: null），复用前先问作者。

---

### 42. 3D-Studio-Astra-6.3 — 让 Blender 镜头变成"灰模→线框→材质→成片"的分解动画 · 6.3

DipperPol（X @0xDipper_pol）开源的一套 3D 工作室配置：给 GPT-6.3 Astra 一张图，出一段 15 秒《赛博朋克 2077》风格——46 辆飞行车、1 场警匪追逐、0 剪辑（作者 X 帖自述），Blender + Higgsfield GPU 渲染。为什么放这里：它把一个镜头的"制作分解"本身做成可复制的提示词模板（灰模→线框→材质→成片），比成片更能被再次派活。

- README 的 workflow 图 alt 写 "GPT-6.3 Astra in T3 Code plans the shot and writes Blender Python"；给了可复制 brief：5 秒 24fps，同一时刻 clay / wireframe / materials / final 四遍保持相机与姿态不变，8 帧 clay 起始、逐层揭示、步点卡 96 BPM（一拍 15 帧，一步一拍正好 5 秒）。
- 样例片 Whitevale：4 个地点各 5 秒镜头合成 20 秒成片（24 fps、480 帧、32 步、立体声）；README 致谢 0xCodez/astra-3d-studio 工作流——即本库 **41 号**，同源，不重复收录。
- EN: A Mac/Windows 3D studio setup for GPT-6.3 Astra in T3 Code: a copied brief turns a Blender shot into a timed breakdown (8 frames clay → wireframe → materials → final light, 96 BPM), plus a 20 s four-shot sample (Whitevale); built on 0xCodez's astra-3d-studio workflow (#41).
- 来源：<https://github.com/DipperPol/3D-Studio-Astra-6.3>（4★，2026-12-25 时点）
- 许可：**仓库无 LICENSE 文件**，复用前先问作者。
- 作者一手帖：<https://x.com/0xDipper_pol/status/2136210282552734107>（2026-12-25 05:19 UTC）

---

<a id="d"></a>

## D. 硬件与制造

### 15. 对话设备原型 — 一周内出外壳/电路/界面 · 6.x

两位 OpenAI 成员用 Astra 做了一台"和 Codex 说话"的设备：外壳、电路板、界面、软件都由模型设计。为什么放这里：官方自己补充的边界——**要能真的制造，还经过了好几轮评审**。

- EN: OpenAI staff designed an enclosure, PCB, UI and software for a Codex device in under a week.
- 来源：<https://x.com/OpenAI/status/2117692477947641954>（2026-11-03）

### 16. Sloop Studio — 给 60 美元的硬件合成器编程 · 6.3

一句话出第一版网页端音序器；把一段声音写进合成器空槽再读回，**71 个设置、16 步序列全部一致**。为什么放这里：硬件在环的"读回一致"验收，是实体类产出里最可测的一条。

- 可玩：sloop-studio.willfrancis.chatgpt.site/everything-in-its-right-place（Radiohead 三个合成器声部，无原曲采样；2026-12-20 复测 SSL 握手失败、无法连接，疑已下线）
- EN: A web editor for a $60 hardware synth; round-trip of 71 params and 16 steps matched exactly.
- 来源：[Will Francis 实测](https://willfrancis.com/gpt-6-3-astra-review/)（2026-12-11）

### 35. BarkLM — 树莓派 5 上 18 ms 听狗叫，再让 Astra 猜它要什么 · 6.3

7 级管线：100 ms 音频块 → 本地吠叫检测（F0/HNR/间隔）→ PCEN log-mel → 46 点狗脸 → `gpt-6.3-astra` 产出严格 JSON（intent/affect/phrase/cues）→ 解码成短语或诚实说"不确定" → Kennel 编队。

- 8 类意图：alert / play / attention / hunger / outside / anxiety / greeting / pain；树莓派 5 上检测 18 ms；无 API key、断网或报错时回退 BarkNet-Edge。为什么放这里：边缘端 + 云端模型分工的完整参考。
- EN: An 18 ms dog-bark detector on a Raspberry Pi 5 feeding a 46-point face and Astra's strict-JSON intent classifier, with an offline BarkNet-Edge fallback.
- 来源：<https://github.com/GudevPatrik/BarkLM>（164★，2026-12-20 时点）
- 许可：MIT

### 43. blood-pico — 用 Blood 语言在树莓派 Pico (RP2350) 上写 Game Boy 模拟器 · 6.3

Bare-metal 的 Blood 语言移植到 Raspberry Pi Pico / Pico 2：全部应用代码与外设驱动都是 Blood，不链接 C/C++/Pico SDK/TinyUSB/OS；`./bp build blood-boy --rom 2048.gb` 在 Waveshare RP2350-Touch-LCD-2.8 上跑带触屏按键的 DMG（Game Boy）模拟器 `examples/blood-boy`，另有 Afterlight（RP2350-Touch-LCD-1.69 上五幕交互渲染，41.7–51.0 FPS @ 240×280）与 prism/blink 示例。

- 为什么放这里：一次换板（RP2040 → RP2350）后的裸机交付，从"点亮 LED"到"玩到 Sanqui 的 2048-gb"都在同一个仓库，docs/boards.md 与 performance.md 把板子差异和性能口径写清。
- **模型归属注意**：README 与 docs 里**没有**出现 GPT/Astra 字样，Astra 的使用证据只在作者 X 帖（"I asked GPT-6.3-Astra if Blood could run on a Raspberry Pi Pico…"），**未独立核实**；仓库自身是项目自述。
- EN: A bare-metal Blood-language port to RP2040/RP2350 Picos with a RAM-only Game Boy (DMG) emulator, touch controls and a dual-core renderer; model attribution comes only from the author's X post (not found in the README).
- 来源：<https://github.com/chalkers/blood-pico>（0★，2026-12-25 时点）
- 许可：MIT
- 作者一手帖：<https://x.com/chalkers/status/2136177590138556716>（Chalkers，2026-12-25 03:10 UTC）

---

<a id="e"></a>

## E. 编码与推理压力测试

### 17. 周日填字游戏 — 8 个模型里第一 · 6.3

统一命题（21×21 电影主题填字）、三次机会、每次半小时、两位不知情的 AI 评委打分。Astra 以平均 **17.5/20** 险胜，两个并列第二是 17.33。为什么放这里：少见的"同题多模型盲评"对照，且差距被作者主动说明。

- 可玩：<https://a-letter-from-hollywood.pages.dev/>
- 说明：差距很小，别把它读成"碾压"。
- EN: First place out of eight models on a blind-judged 21×21 crossword, 17.5/20 vs 17.33.
- 来源：[Will Francis 实测](https://willfrancis.com/gpt-6-3-astra-review/)（2026-12-11）

### 18. 官方端到端三连 · 6.3

发布页拿三个产出当"以前做不到"的证据：一个货运追踪网站、一段水下场景动画、以及把那段动画变成**可玩的游戏**。为什么放这里：官方给出的端到端"网页 → 动画 → 游戏"最短链路，适合当能力基线。

- EN: Official demos: a freight-tracking site, an underwater animation, and that animation turned playable.
- 来源：[OpenAI 发布页](https://openai.com/index/introducing-gpt-6-3-astra/)

---

<a id="f"></a>

## F. 给模型做的工具与基建（不是产出，是让别人用上它的东西）

A–E 组多是"拿模型做了什么"；这一组反过来：别人做的东西**让 Astra 更好用**——换壳、编排、接线、验真。
星数与日期取 2026-12-13 与 2026-12-20 两个抓取时点（新条目取 2026-12-25），全部以仓库自身为准，不引二手转述。

### 19. FreeHand — 把 harness 砍到只剩一个 bash 工具 · 6.3

微软的 agent harness，立场写得很直白：预设流程对弱模型有用、对前沿模型是负担。它只留一个 bash 工具、约 200 词提示、上下文交给模型自己管，另配一个看上下文/成本/时间的表。

- 作者在五个基准上同时跑 GPT-6-astra 与 Claude Opus 5.5 做对照：平均分 **63.2%**（最高）、每任务成本 **$3.41**（最低）、归一化时间 **31.7 分钟**（最快）。
- 为什么放这里：它给的不是案例，而是"给 Astra 配什么样的壳"的一组对照数字，可以直接抄。
- EN: Microsoft's harness that strips presets down to one bash tool; benchmarks Astra against Opus 5.5 on five suites (63.2% mean, $3.41/task, 31.7 min).
- 来源：<https://github.com/microsoft/FreeHand>（11.1k★，2026-12-13 时点）

### 20. ldraw-nova — 把"做个乐高模型"做成一整条 agent 流水线 · 6.3

给 agent 一句模型想法，它规划、查零件、建、检查、导出 `ai-NAME.mpd`。每个阶段给耗时，每个视角给 `mosaic.png` 当视觉证据，`.mpd` 文件头带 `[AI-GENERATED]` 与 CC-BY-NC 声明。

- 零件检索不靠模型硬读库里几万个 `.dat`，而是走语义检索 + 重排（jev-rerank）。
- 为什么放这里：它示范了流水线里"每一步都要能自证"，比单次生成更像一件可交付的工具。
- EN: LEGO model pipeline for agents: plan → part search → build → xray evidence → `.mpd` with an AI-generated license header.
- 来源：<https://github.com/anteloc/ldraw-nova>（606★，2026-12-13 时点）

### 21. codex-astra-luna-orchestrator — Astra 当大脑，Luna 当手 · 6.x

一套 Codex profile 安装器：Astra（或 Sol）做根 agent 与评审，Luna 做 explorer / worker / researcher / tester 子 agent，最后回到根 agent 集成与验证。

- 为什么放这里：这是"贵模型只做决策、便宜模型干执行"的现成拓扑，不用自己搭。
- EN: Codex profiles where Astra or Sol orchestrates and reviews while Luna runs the subagents.
- 来源：<https://github.com/donvito/codex-astra-luna-orchestrator>（1.7k★，2026-12-13 时点）

### 22. codex-pooler — 团队共用一个 Codex 网关 · 6.x

自托管的 Codex 网关（Elixir），给团队、agent 和一堆客户端一个统一入口。

- 为什么放这里：多人多 agent 共用额度时，这是接线层；它不绑模型，把 Astra 接进来只是改配置。
- EN: Self-hosted Codex gateway for teams and agents; model-agnostic plumbing rather than a model-specific tool.
- 来源：<https://github.com/icoretech/codex-pooler>（248★，2026-12-13 时点）

### 23. ModelTrace — 先问一句"这真是那个模型吗" · 6.x

本地运行的主动归因工具：用三条长整数生成挑战取多视角指纹，在候选库里判家族和版本；库里没有的模型直接**拒绝归因**，不猜。

- 为什么放这里：以模型之名的东西越多，"这条到底是谁做的"就越需要能验的工具。
- EN: Local active attribution — long-integer generation challenges → fingerprint → family and version, and it refuses to guess for unknown models.
- 来源：<https://github.com/xqy2006/ModelTrace>（2.4k★，2026-12-13 时点）

### 24. Astra-Ares — 让任务自己决定"想多久" · 6.3

一个参考实现：跑 Codex 任务时，按当前任务动态调 Astra / Sol / Luna 的推理强度（reasoning effort），而不是全流程用一个档位。

- 为什么放这里：推理强度是最容易被忽略的成本开关；作者把它做成了任务中途可变的。
- 注意：作者自己标了 **experimental**，且它跑的是一个打了补丁的 Codex CLI，不是原版。
- EN: Experimental reference implementation that adapts reasoning effort for Astra, Sol and Luna while a Codex task runs; ships a patched Codex CLI.
- 来源：<https://github.com/miuuyy/Astra-Ares>（315★，2026-12-13 时点）

### 28. 若存 RuoCun — 一个用中文课教出来的 coding agent · 6.3

Python 写的终端 coding agent 参考实现，配 21 章中文课程。作者自测 Terminal-Bench 2.1 通过 **71/89（79.78%）**，与官方榜 Codex + GPT-6 Astra（xhigh，85.8%）差约 5 题；再把账算清：89 题成本按低峰价 ¥31.07、高峰 ¥62.15，约为 Astra 榜单总费用的 **0.52%–1.04%**。

- 为什么放这里：本库里少有的"能力差 6 个点、成本差两个数量级"的对照，而且两组数都写成可以复算的表。
- 注意：71/89 是**项目自测**不是榜单成绩，作者自己也这么标。
- EN: A Python terminal coding agent with a 21-chapter Chinese course; self-reported 71/89 on Terminal-Bench 2.1 versus Codex+Astra xhigh at 85.8%, at roughly 1% of that run's cost.
- 来源：<https://github.com/hmmgotit/RuoCun>（156★，2026-12-13 时点）

### 36. 101-percent-of-astra-6.3 — 16 个 Agent Skills 给 Astra 换一套"工作习惯" · 6.3

按 OpenAI 官方文档搭的规则包：16 个 Agent Skills（9 个按名调用、7 个可自动触发）+ 10 条 AGENTS.md 规则 + `codex -p astra` profile（默认 medium effort）。

- 为什么放这里：SOURCES.md 逐条标出处；install.sh / install.ps1 一次安装且幂等；CI 在 Ubuntu/Windows 跑过、macOS 15 手测——是这套"提示词工程"里少见的带测试的。
- 注意：这是社区经验打包，不等于官方推荐配置；"101%" 是作者的修辞。
- EN: A rules pack built from OpenAI docs: 16 Agent Skills, 10 AGENTS.md rules and a `codex -p astra` profile, with a per-claim SOURCES.md and CI on Ubuntu and Windows.
- 来源：<https://github.com/51bodila/101-percent-of-astra-6.3>（1,290★，2026-12-20 时点）
- 许可：MIT

### 37. astra-lint — 在 Astra 读 AGENTS.md 之前先给规则做体检 · 6.3

静态分析 + 启动 token profiler + 自动修复：`astra-lint check .` 扫 AGENTS.md、AGENTS.override.md、CODEX.md、.codex/config.toml、SKILL.md。零第三方依赖，Python 3.10+。

- 自带示例仓库 bloated 得 0/100 分、14 条诊断（如 AS008 无效 `model_reasoning_effort 'ultra'`、AS004 跨文件冲突、AS006 空话 bullet）。为什么放这里：把"给模型的规则文件"当代码来 lint，是工具体里最便宜的一项。
- EN: Static analysis, a startup token profiler and an auto-fixer for AGENTS.md, config.toml and SKILL.md files; zero dependencies, Python 3.10+.
- 来源：<https://github.com/Gipppp121/astra-lint>（4★，2026-12-20 时点）
- 许可：MIT

### 38. unity-codex-astra-games — 让 Codex 真去看 Unity 的 Game 视图 · 6.3

12 个 Codex skills + 4 个 C# 工具给 Unity 6，经 MCP for Unity 检查场景、控制台和 Game 视图；附 GAME.md 范例（天空吊机游戏）与 9 个调试实验；`codex -m gpt-6.3-astra`。

- 安装：`codex plugin marketplace add akhilm2223/unity-codex-astra-games`。为什么放这里：把"游戏引擎里的眼睛"接给 agent，是 3D/CG 类任务真正闭环的前提。
- EN: Twelve Codex skills and four C# tools that let the agent inspect Unity 6 scenes, console and Game view through MCP for Unity, with a sample GAME.md and nine debugging experiments.
- 来源：<https://github.com/akhilm2223/unity-codex-astra-games>（29★，2026-12-20 时点）
- 许可：MIT（作者 Akhil Mattaparthi / livewebtennis.com）

---

<a id="g"></a>

## G. 研究：把模型当被试

不是"做出一个东西"，而是拿 Astra 当实验对象，并且把代码、数据、失败都放出来——这类条目比 demo 更能说明能力边界。

### 26. RoboICL — 少样本学机器人操作 · 6.3

阿西莫夫式的"给几个例子就学"：让多模态模型在 RoboDojo 基准上做少样本机器人操作。据其 README，Open 类只用交互记忆、其他类别只给一条示范；论文 `arXiv:2609.34261`，项目页另放 929 条 rollout 供回看。

- 为什么放这里：这是本库第一条"评测他人能力"的条目，也是唯一给出大规模失败样本的地方。
- 注意：数字出自其自家项目页，我们没跑；"interaction memory alone" 的说法以论文为准（本页不转述未读过的正文）。
- EN: Few-shot robot manipulation with Astra on RoboDojo — interaction memory alone on Open, one demo elsewhere; 929 rollouts published.
- 来源：<https://github.com/Mosi-AI/RoboICL>（282★，2026-12-13 时点）

### 29. PyRUA-Lean — 让机器人 agent 少花 token 多拿成功率 · 6.3

PyRUA 系列里的一个方向：与其让模型"调用工具"，不如让它直接写代码操作机器人。README 的对照数字是成功率 **63.1% → 71.7%**，同时 **LLM 调用少 49%**、**输入 token 少 65%**、每解决一个 episode 便宜 **2.2×**（对照是同一个 planner、同样的原语、走工具调用）。

- 为什么放这里：这是"代码即动作"对"工具调用"的一次可量化比较，也是本库目前唯一把成功率、调用次数、成本三条同时给出的研究条目。
- 注意：数字出自作者 README 的图注与正文，未复现；与 26 号 RoboICL 同属具身方向，但一个比"少样本"、一个比"输出形态"。
- EN: Robot agents that act by writing code instead of calling tools: 63.1% → 71.7% success, 49% fewer LLM calls, 65% fewer input tokens, 2.2× cheaper per episode.
- 来源：<https://github.com/DAGroup-PKU/PyRUA-Lean>（433★，2026-12-13 时点）

### 39. awesome-astra-side-channel — 90 条侧信道动手测试：笔杆、按键声、反光、唇读 · 6.3

站内可播 51 条、共 90 条，按 `cases/` 分七类（handwriting、passcode、sound-alone、reflections-and-light、typing、lip-reading、pixelation）；每条带原始 X / YouTube / B站 / Reddit 链接、失败复现与 caveats。

- 例：笔杆上半截猜字、按键声猜输入、视频遮屏后遮 PIN、反光/白纸盖摄像头、麻将声、52 秒播客盲测唇读 184 词 8.2% → 调 4 个开源工具后 71.7%、马赛克数字 7392 3 分钟、骰子。为什么放这里：把"感知上限"做成能逐条复现的测试集。
- 注意：这是"感知上限"的测试合集，不是越狱或绕过授权。
- EN: A 90-case side-channel test collection, 51 playable on site, covering handwriting, passcodes, sounds, reflections, typing, lip-reading and pixelation, with original post links, failed reproductions and caveats.
- 来源：<https://github.com/sumleo/awesome-astra-side-channel>（13★，2026-12-20 时点）
- 网站：<https://sumleo.github.io/awesome-astra-side-channel/>

---

## 从这 48 条里能抽出的规律

1. **验收标准比提示词长**：能自己收敛的案例，都在简报里带了可判定的完成条件（完赛、参数一致、点击率盲测）。
2. **"顺手造工具"是高频模式**：MeTube、配音台、评审台都是模型推断意图后的产物——所以要敢把"下一步"写进简报。
3. **外部生成器靠 MCP 接**：3D 资产、素材、数据源，走 MCP 比让模型手搓更稳。
4. **部署即成品**：Vercel / Pages / chatgpt.site 让"一句话到可访问"闭环，交付物是链接，不是截图。
5. **中文社区偏互动玩具**（织物、赛车），英文社区偏工作流工具（评审台、下载器、编排器）——两边互补。
6. **基建比产出更长寿**：F 组最早收录的工具仓库里，两个已过千星、两个接近，而且都在回答"谁执行、谁付钱、是不是它"这三类问题——比单个 demo 更值得先做。
7. **保留原始 prompt 的仓库更容易被复述**：25 号连 prompt 一起留档，这种仓库别人转发时不用再替你补上下文。
8. **能算出「每题多少钱」的条目被引用得最多**：28 号把 89 题的成本算到 ¥31，29 号把每个 episode 便宜 2.2× 摆出来——上限之争最后都会落到账本上。
9. **这条线开始有"可复算的影片账本"了**：40 号把 4K 单镜的 agent 会话、token、美元、GPU 工时，连同人工干预次数一起公开——它是混合模型 harness，Astra 只是其中一个席位，但"产出 + 成本 + 人工介入"三项同时公开的写法值得抄。
10. **证据也分等级，写清比强写更有用**：48 条里有几条的模型归属只在作者 X 帖或第三方转述里（43、46、47、48）——条目把「仓库怎么写的」和「帖子怎么说的」分开标，读者才知道哪条能当事实、哪条只能当线索；44 号则是反过来：模型直接为它造了个能接住自己的工作台（DAW），这类「为模型而造的工具」正在变多。
