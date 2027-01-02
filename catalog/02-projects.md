# 02 · 项目库

120 条（74 个案例 + 22 个工具与基建 + 24 条研究与测试），按"产出形态"分组。每条都给：做了什么、为什么放这里、来源；能算数的都写清口径。
**编号按收录时间排，分组按产出形态**，所以个别组的编号不连续——顺手补进来的新条目不会让旧编号全体移位。
标 **6.3** 的是这一代；标 **6.x** 的是前代 Astra（6 / 6.2），放进来是因为方法仍然照搬得动。

> **读法：** 每条统一为「标题 → 一到两条要点 → `EN:` 一句英文 → `来源：`链接 → `许可：`（只在许可证确认时写；自 2026-12-25 起的新增条目要求有明确开源许可，更早的 1–39 号条目保持原样）」。
> 数字默认是**作者自报、我们未复现**；只有写了"复测/已核对"的才是本仓库核过的。

---

<p align="center">
<a href="#a">A 评审台</a> · <a href="#b">B 游戏/3D</a> · <a href="#c">C 音视频</a> · <a href="#d">D 硬件</a> · <a href="#e">E 压力测试</a> · <a href="#f">F 工具与基建</a> · <a href="#g">G 研究</a><br>
<b>最新：</b><a href="#40-nano-code2video--nanolize--用公开模型复现gpt-ada-同款4k-代码视频--63">40 nanolize</a> · <a href="#43-blood-pico--用-blood-语言在树莓派-pico-rp2350-上写-game-boy-模拟器--63">43 blood-pico</a> · <a href="#44-tempu--给-codex默认-gpt-63-astra在-daw-里干活的工具不是-astra-自制作品--63">44 TEMPU（工具）</a> · <a href="#45-anime-train--gpt-63-astra-写的-33-秒动漫镜头镰仓踏切blender-52--63">45 Anime Train</a> · <a href="#46-blind-crest--头盔视角的-threejs-摩托车竞速--63">46 blind-crest</a> · <a href="#47-micro-voice-isolation--rust-流式语音隔离只留离麦克风最近的人--63">47 micro-voice-isolation</a> · <a href="#48-goat-bench--盲测物理数据评史上最伟大运动员再恢复真名看偏见--63">48 GOAT-BENCH</a> · <a href="#49-versal--语言可控的跨本体机器人操作模型astra-当上层大脑--63">49 Versal</a> · <a href="#50-codex-gemini-config--给-codexastra30-规则做体检的全局配置与只读审计器--63">50 codex-gemini-config</a> · <a href="#51-kanadeus--让-coding-agent-从一张插画重绘绑骨并逐帧批注的-2d-动画工作台--63">51 Kanadeus（工具）</a> · <a href="#52-first-breath--gpt-63-astra-写的-66-秒纯代码影片c-光追--openai-sound--63">52 First Breath</a> · <a href="#53-changthang-drive羌塘无人区-769-mb-单文件-threejs-越野游戏--63">53 Changthang Drive</a> · <a href="#54-event-horizon--12-lights-of-astra51-kb-单文件黑洞光追--可玩轨道飞行--63">54 EVENT HORIZON</a> · <a href="#55-few-shot-imagenet--gpt-63-astra-写的-742-行无神经网络分类器-vs-调过的-resnet--63">55 Few-shot ImageNet</a> · <a href="#56-dino-forest--14-小时从零做出的-unreal-engine-59-恐龙森林游戏opus-56--gpt-63-astra--63">56 Dino Forest</a> · <a href="#57-astra-hand--用累计-500-的-token-把一只程序化-3d-手从-10-精修到-500--63">57 astra-hand</a> · <a href="#58-ravine--rust--webgpu-程序化瀑布雨林零-3d-资源--63">58 Ravine</a> · <a href="#59-pizza-lab--100-个说明书会撒谎的披萨店物理基准astra-695-居首--63">59 Pizza Lab（研究）</a> · <a href="#60-cpp-3d-styles--630-个-c-3d-风格配方与-16-部长片全部由-astra-写成--63">60 cpp-3d-styles</a> · <a href="#61-polygon-tilings--多边形铺砌的-18-篇研究笔记大量使用-astra--63">61 polygon-tilings（研究）</a> · <a href="#62-3danimals--单图动物网格重建--动作生成magicpony--3d-fauna--ponymation-63">62 3DAnimals（相关工具）</a> · <a href="#63-symplect3d--不靠-nvidia-gpu-的程序化-3d-物理与-cpu-渲染引擎--63">63 symplect3d</a> · <a href="#64-espgotchi--把-esp-mosaico-变成自家狗狗的电子宠物astra-写引擎opus-56-建模--63">64 ESPgotchi</a> · <a href="#65-dexharness--给机械手用的-harness把-gpt-63-astra-在-dexbench-的成功率从-447-提到-763--63">65 DexHarness（工具）</a> · <a href="#66-xn-agent-link--让-codexgpt-63-astra与-antigravitygemini-neon在本机互相派活审查--63">66 XN-agent-link（工具）</a> · <a href="#67-emery-cars--30-个-gpt-63-astra-agent-用六种语言画同一辆体素跑车--63">67 emery-cars（研究）</a> · <a href="#68-physics-tower--39-份物理塔模拟多花-token-能不能换来更少代码--63">68 physics-tower（研究）</a> · <a href="#69-orbit--通宵做出来的原生-iosipados-电脑遥控台--63">69 Orbit</a> · <a href="#70-edinburgh-through-the-lens--用-gpt-63-astra-在-blender-重建雨后的爱丁堡老城--63">70 Edinburgh</a> · <a href="#71-windbell-harbour记忆星海--风铃港-在玻璃球里航行的-threejs-节奏互动游戏--63">71 Windbell Harbour</a> · <a href="#72-theaters-of-19421944--三场二战战场-3d-互动展与六轮提示词复原--63">72 Theaters of 1942–1944</a> · <a href="#73-blubber-blitz--按体脂率算攻击的-3d-动物生存小游戏--63">73 Blubber Blitz</a> · <a href="#74-moonbloom--一千万个彩色椭圆拼出的-8k-壁纸与离线渲染器--63">74 Moonbloom</a> · <a href="#75-intact-zero-hl--5099-字节纯-python-策略通过-5-个双臂机器人任务零演示--63">75 intact-zero-hl（研究）</a> · <a href="#76-cable-car-bench--同一句-prompt-下-gpt-63-astra-与-glm-53-的-blender-街景对比--63">76 cable-car-bench（研究）</a> · <a href="#77-codex-reasoning-audit--54292-轮取证gpt-63-astra-的推理去哪了--63">77 codex-reasoning-audit（研究）</a> · <a href="#78-two-real-tasks-benchmark--三个模型做两个真实任务并量出-gpt-63-astra-的周限额消耗--63">78 two-real-tasks-benchmark（研究）</a> · <a href="#79-stillpoint--可以停时间的英式海边小村150-位居民自己的计划与记忆--63">79 Stillpoint</a> · <a href="#80-minamo-house--从平面图长出的日式住宅astra-63-先建opus-56-接手细节--63">80 Minamo House</a> · <a href="#81-saint-vaire--同一座哥特教堂opus-56-与-astra-63-各建约-10-小时--63">81 Saint Vaire</a> · <a href="#82-yingxian--1056--应县木塔的纯代码重建交互-3d-展陈--73-秒-blender-cycles-影片--63">82 Yingxian</a> · <a href="#83-varshavskaya--用三段手机视频重建可步行的莫斯科雪院浏览器--vr--63">83 Varshavskaya</a> · <a href="#84-sonexo--开源-2d3d-音乐地图按节奏和声与流派找相似歌曲--63">84 Sonexo</a> · <a href="#85-pinewood-3d--night-shift--单文件-3d-电气培训模拟器追查跳闸与四台读卡器失电--63">85 Pinewood 3D</a> · <a href="#86-nearlymac--用-rust-给-windows-1011-套一层-macos-风格桌面--63">86 nearlyMac</a> · <a href="#87-the-living-shelters--40-秒虚构野生动物纪录片12-个-blender-镜头零视频生成--63">87 The Living Shelters</a> · <a href="#88-pure-code-animation--207-秒-11-动漫镜头的纯代码重制astra-63-默认-41-分钟-vs-持久模式约-23-小时--63">88 Pure-Code Animation</a> · <a href="#89-guitar-pro-mcp-tools--让-ai-agent-读写与修订-guitar-pro-曲谱的本机-mcp-服务器--63">89 Guitar Pro MCP Tools（工具）</a> · <a href="#90-codex-please-stop-overdefending--用一份-agentsmd-治-codex-的过度防御73-个真实-pr333-次离线跑--63">90 codex-please-stop-overdefending（工具）</a> · <a href="#91-whiteboard-ai-tutor--6-模型白板教学基准gpt-63-astra-试点-8-题对-7-题--63">91 Whiteboard AI Tutor（研究）</a> · <a href="#92-mx-motion--用-gpt-63-astra-写成的-windows-指针与拖动平滑工具--63">92 MX-Motion</a> · <a href="#93-bellweather-the-golden-trail--gpt-63-astra-参与搭建的-threejs-港口故事书--63">93 Bellweather</a> · <a href="#94-neuchâtel-3d--gpt-astra-63-与-claude-共建的浏览器-3d-城市--63">94 Neuchâtel 3D</a> · <a href="#95-agentic-character-modeling--astra-63-做出的六套可动-3d-头像与分层工具--63">95 Agentic Character Modeling</a> · <a href="#96-montréal-vice--11-蒙特利尔浏览器游戏与多模型贡献台账--63">96 Montréal Vice</a> · <a href="#97-hournull--给-ai-agent-只读安全日志的-mcp-与注入基准--63">97 hournull</a> · <a href="#98-codex-fingerprint-guard--给-gpt-63-astra-对话做指纹验真的-codex-插件--63">98 Codex Fingerprint Guard</a> · <a href="#99-serving-round-once-int8-models-with-fp4-tensor-cores--在-fp4-张量核心上精确仿真-int8-推理--63">99 INT8 on FP4</a> · <a href="#100-normality-of-the-isospectral-commuting-variety--署名-gpt-astra-63-的代数几何预印本--63">100 Isospectral Commuting Variety</a> · <a href="#101-testing-llms-for-physical-ai--gpt-63-astra-vs-claude-opus-56-的机器狗同题测试--63">101 Testing LLMs for Physical AI</a> · <a href="#102-opus-56-vs-astra-63-five-browser-games--同一提示与时长下的五款游戏对照--63">102 Opus vs Astra 5 Games</a> · <a href="#103-complex-geometry-in-lean--gpt-63-astra-作为主力的-lean-4-复几何形式化--63">103 Complex Geometry in Lean</a> · <a href="#104-boundary-limits-and-weighted-rigidity-for-rank-one-hecke-characters--gpt-63-astra-主导的-lean-数论研究--63">104 Rank-one Hecke</a> · <a href="#105-symmetric-pentagons-and-induced-cycles-in-rational-three-space--gpt-63-astra-与-opus-56-合作的-lean-4-证明--63">105 Symmetric Pentagons</a> · <a href="#106-odd-coplanar-vector-cycles-in-three-dimensions--gpt-63-astra-主导的共面向量圈研究--63">106 Coplanar Odd Cycles</a> · <a href="#107-fincompliance-bench--香港跨境金融合规红队基准astra-是唯一过门模型--63">107 FinCompliance-Bench</a> · <a href="#108-opensky--用-gpt-63-astra-写成的开源桌面-ai-代理macos--windows--linux--63">108 Opensky</a> · <a href="#109-astra-games--gpt-63-astra-全程自主做出的四款可玩游戏unity--unreal--threejs--63">109 Astra Games</a> · <a href="#110-my-advisor-uses-ai--gpt-63-astra-全程自主做出的-14-天读研喜剧互动漫画游戏--63">110 My Advisor Uses AI</a> · <a href="#111-ringstrain--gpt-63-astra-在-persistent-模式做的-smiles-环张力能计算器--63">111 Ringstrain</a> · <a href="#112-home-loom--用-gpt-63-astra-做出来的浏览器分支续写工作台river-1-base--63">112 Home Loom</a> · <a href="#113-candy-apple-gravity--敲碎苹果糖壳让碎片绕果成环的-threejs-互动实验--63">113 Candy Apple Gravity</a> · <a href="#114-ai-home--由-gpt-63-astra-协助写成的多居民-ai-陪伴小屋--63">114 AI Home</a> · <a href="#115-nvidium--shaders--用-gpt-63-astra-high-让-nvidium-与-iris-光影兼容的实验构建--63">115 Nvidium + shaders</a> · <a href="#116-box-ko-lab--48-小时做出-50-个可玩-3d-浏览器-demoastra-63-与-opus-56-协助--63">116 Box KO Lab</a> · <a href="#117-leaves-and-symplectic-singularities--署名-astra-63-的-66-页表示论研究草稿--63">117 Leaves</a> · <a href="#118-steady-square-free-words-from-lists-of-size-5--gpt-63-astra-主导的-lean-4-组合词证明--63">118 Steady words</a> · <a href="#119-domination-game-half-disproof--gpt-63-astra-发现-13-点分量并形式化的-lean-4-反证--63">119 Domination game</a> · <a href="#120-you-are-the-boss-three-games-made-by-ai-in-30-minutes--100-agent-群刷同题的三模型对照--63">120 You are the boss</a> · <a href="#121-realistic-3d-benchmark--在-m1-8gb-上横评-8-种提示词技能生成同一雨巷场景--63">121 Realistic 3D Benchmark</a> · <a href="#122-windows-ai-command-reliability-lab--10135-条-astra-命令与-windows-执行可靠性实验--63">122 Windows Command Lab</a>
</p>

<details>
<summary><b>展开全部 120 条目录（手机上点这里）</b></summary>

| 组 | 条目 |
| --- | --- |
| [A · 评审台与小工具](#a) | [1 MeTube](#1-metube--youtube-选题盲测台--63) · [2 ReelDrop](#2-reeldrop--mac-上的-youtube-下载器--63) · [3 配音工作台](#3-配音工作台--先录人声动画回头对齐--63) · [27 Academic Figure Generator](#27-academic-figure-generator--论文段落--可编辑示意图--63) · [69 Orbit](#69-orbit--通宵做出来的原生-iosipados-电脑遥控台--63) · [86 nearlyMac](#86-nearlymac--用-rust-给-windows-1011-套一层-macos-风格桌面--63) · [92 MX-Motion](#92-mx-motion--用-gpt-63-astra-写成的-windows-指针与拖动平滑工具--63) · [108 Opensky](#108-opensky--用-gpt-63-astra-写成的开源桌面-ai-代理macos--windows--linux--63) · [111 Ringstrain](#111-ringstrain--gpt-63-astra-在-persistent-模式做的-smiles-环张力能计算器--63) · [112 Home Loom](#112-home-loom--用-gpt-63-astra-做出来的浏览器分支续写工作台river-1-base--63) · [114 AI Home](#114-ai-home--由-gpt-63-astra-协助写成的多居民-ai-陪伴小屋--63) |
| [B · 浏览器游戏与 3D 场景](#b) | [4 Storm Passage](#4-storm-passage--3d-帆船--63) · [5 Inside Music Studio](#5-inside-music-studio--把一首歌拆开飞进去--63) · [6 filament](#6-织物实验室-filament--可以上手撕的布料--62) · [7 Melee Royale](#7-melee-royale--25-年前的-gamecube-游戏改成-100-人网页大逃杀--6x) · [8 storm-race](#8-四驱车游戏-storm-race--6x) · [9 海洋生存游戏](#9-单文件海洋生存游戏--62) · [10 3D 飞行游戏](#10-3d-飞行游戏--hyper3d-rodinmcp--6x) · [25 One Shot 两连测](#25-one-shot-游戏两连测--保留原始-prompt-与-html--6x) · [30 Gensokyo-3D](#30-gensokyo-3d--程序化生成的东方幻想乡33-区-2863-间室内--63) · [31 salmon-run](#31-salmon-run--一片三文鱼在-webgpu-里逆流而上--63) · [32 DUT-Modeling](#32-dut-modeling--24-小时持续模式从空场景重建大连理工凌水校区--63) · [33 astra-char-motion](#33-astra-char-motion--没有动捕和动画片段让机器人走路打拳--63) · [46 blind-crest](#46-blind-crest--头盔视角的-threejs-摩托车竞速--63) · [47 micro-voice-isolation](#47-micro-voice-isolation--rust-流式语音隔离只留离麦克风最近的人--63) · [53 Changthang Drive](#53-changthang-drive羌塘无人区-769-mb-单文件-threejs-越野游戏--63) · [54 EVENT HORIZON](#54-event-horizon--12-lights-of-astra51-kb-单文件黑洞光追--可玩轨道飞行--63) · [56 Dino Forest](#56-dino-forest--14-小时从零做出的-unreal-engine-59-恐龙森林游戏opus-56--gpt-63-astra--63) · [57 astra-hand](#57-astra-hand--用累计-500-的-token-把一只程序化-3d-手从-10-精修到-500--63) · [58 Ravine](#58-ravine--rust--webgpu-程序化瀑布雨林零-3d-资源--63) · [63 symplect3d](#63-symplect3d--不靠-nvidia-gpu-的程序化-3d-物理与-cpu-渲染引擎--63) · [70 Edinburgh](#70-edinburgh-through-the-lens--用-gpt-63-astra-在-blender-重建雨后的爱丁堡老城--63) · [71 Windbell Harbour](#71-windbell-harbour记忆星海--风铃港-在玻璃球里航行的-threejs-节奏互动游戏--63) · [72 Theaters of 1942–1944](#72-theaters-of-19421944--三场二战战场-3d-互动展与六轮提示词复原--63) · [73 Blubber Blitz](#73-blubber-blitz--按体脂率算攻击的-3d-动物生存小游戏--63) · [79 Stillpoint](#79-stillpoint--可以停时间的英式海边小村150-位居民自己的计划与记忆--63) · [80 Minamo House](#80-minamo-house--从平面图长出的日式住宅astra-63-先建opus-56-接手细节--63) · [81 Saint Vaire](#81-saint-vaire--同一座哥特教堂opus-56-与-astra-63-各建约-10-小时--63) · [82 Yingxian](#82-yingxian--1056--应县木塔的纯代码重建交互-3d-展陈--73-秒-blender-cycles-影片--63) · [83 Varshavskaya](#83-varshavskaya--用三段手机视频重建可步行的莫斯科雪院浏览器--vr--63) · [84 Sonexo](#84-sonexo--开源-2d3d-音乐地图按节奏和声与流派找相似歌曲--63) · [85 Pinewood 3D](#85-pinewood-3d--night-shift--单文件-3d-电气培训模拟器追查跳闸与四台读卡器失电--63) · [93 Bellweather](#93-bellweather-the-golden-trail--gpt-63-astra-参与搭建的-threejs-港口故事书--63) · [94 Neuchâtel 3D](#94-neuchâtel-3d--gpt-astra-63-与-claude-共建的浏览器-3d-城市--63) · [95 Agentic Character Modeling](#95-agentic-character-modeling--astra-63-做出的六套可动-3d-头像与分层工具--63) · [96 Montréal Vice](#96-montréal-vice--11-蒙特利尔浏览器游戏与多模型贡献台账--63) · [109 Astra Games](#109-astra-games--gpt-63-astra-全程自主做出的四款可玩游戏unity--unreal--threejs--63) · [110 My Advisor Uses AI](#110-my-advisor-uses-ai--gpt-63-astra-全程自主做出的-14-天读研喜剧互动漫画游戏--63) · [113 Candy Apple Gravity](#113-candy-apple-gravity--敲碎苹果糖壳让碎片绕果成环的-threejs-互动实验--63) · [115 Nvidium + shaders](#115-nvidium--shaders--用-gpt-63-astra-high-让-nvidium-与-iris-光影兼容的实验构建--63) · [116 Box KO Lab](#116-box-ko-lab--48-小时做出-50-个可玩-3d-浏览器-demoastra-63-与-opus-56-协助--63) |
| [C · 音视频与多模态](#c) | [11 3D 足球回放](#11-3d-足球回放--从电视转播重建--63) · [12 网球 3D 轨迹](#12-网球回合--3d-轨迹官方-demo--63) · [13 英国 3D 天气地图](#13-英国-3d-天气地图--63) · [14 22 页 PowerPoint](#14-22-页-powerpoint--63) · [34 Liar Liar](#34-liar-liar--逐帧对手势和嘴上说的对不上--63) · [40 nanolize](#40-nano-code2video--nanolize--用公开模型复现gpt-ada-同款4k-代码视频--63) · [45 Anime Train](#45-anime-train--gpt-63-astra-写的-33-秒动漫镜头镰仓踏切blender-52--63) · [48 GOAT-BENCH](#48-goat-bench--盲测物理数据评史上最伟大运动员再恢复真名看偏见--63) · [52 First Breath](#52-first-breath--gpt-63-astra-写的-66-秒纯代码影片c-光追--openai-sound--63) · [74 Moonbloom](#74-moonbloom--一千万个彩色椭圆拼出的-8k-壁纸与离线渲染器--63) · [87 The Living Shelters](#87-the-living-shelters--40-秒虚构野生动物纪录片12-个-blender-镜头零视频生成--63) · [88 Pure-Code Animation](#88-pure-code-animation--207-秒-11-动漫镜头的纯代码重制astra-63-默认-41-分钟-vs-持久模式约-23-小时--63) |
| [D · 硬件与制造](#d) | [15 对话设备原型](#15-对话设备原型--一周内出外壳电路界面--6x) · [16 Sloop Studio](#16-sloop-studio--给-60-美元的硬件合成器编程--63) · [35 BarkLM](#35-barklm--树莓派-5-上-18-ms-听狗叫再让-astra-猜它要什么--63) · [43 blood-pico](#43-blood-pico--用-blood-语言在树莓派-pico-rp2350-上写-game-boy-模拟器--63) · [64 ESPgotchi](#64-espgotchi--把-esp-mosaico-变成自家狗狗的电子宠物astra-写引擎opus-56-建模--63) |
| [E · 编码与推理压力测试](#e) | [17 周日填字游戏](#17-周日填字游戏--8-个模型里第一--63) · [18 官方端到端三连](#18-官方端到端三连--63) |
| [F · 给模型做的工具与基建](#f-给模型做的工具与基建不是产出是让别人用上它的东西) | [19 FreeHand](#19-freehand--把-harness-砍到只剩一个-bash-工具--63) · [20 ldraw-nova](#20-ldraw-nova--把做个乐高模型做成一整条-agent-流水线--63) · [21 codex-astra-luna-orchestrator](#21-codex-astra-luna-orchestrator--astra-当大脑luna-当手--6x) · [22 codex-pooler](#22-codex-pooler--团队共用一个-codex-网关--6x) · [23 ModelTrace](#23-modeltrace--先问一句这真是那个模型吗--6x) · [24 Astra-Ares](#24-astra-ares--让任务自己决定想多久--63) · [28 若存 RuoCun](#28-若存-ruocun--一个用中文课教出来的-coding-agent--63) · [36 101-percent-of-astra-6.3](#36-101-percent-of-astra-63--16-个-agent-skills-给-astra-换一套工作习惯--63) · [37 astra-lint](#37-astra-lint--在-astra-读-agentsmd-之前先给规则做体检--63) · [38 unity-codex-astra-games](#38-unity-codex-astra-games--让-codex-真去看-unity-的-game-视图--63) · [44 TEMPU](#44-tempu--给-codex默认-gpt-63-astra在-daw-里干活的工具不是-astra-自制作品--63) · [50 codex-gemini-config](#50-codex-gemini-config--给-codexastra30-规则做体检的全局配置与只读审计器--63) · [51 Kanadeus](#51-kanadeus--让-coding-agent-从一张插画重绘绑骨并逐帧批注的-2d-动画工作台--63) · [62 3DAnimals](#62-3danimals--单图动物网格重建--动作生成magicpony--3d-fauna--ponymation-63) · [65 DexHarness](#65-dexharness--给机械手用的-harness把-gpt-63-astra-在-dexbench-的成功率从-447-提到-763--63) · [66 XN-agent-link](#66-xn-agent-link--让-codexgpt-63-astra与-antigravitygemini-neon在本机互相派活审查--63) · [89 Guitar Pro MCP Tools](#89-guitar-pro-mcp-tools--让-ai-agent-读写与修订-guitar-pro-曲谱的本机-mcp-服务器--63) · [90 codex-please-stop-overdefending](#90-codex-please-stop-overdefending--用一份-agentsmd-治-codex-的过度防御73-个真实-pr333-次离线跑--63) · [97 hournull](#97-hournull--给-ai-agent-只读安全日志的-mcp-与注入基准--63) · [98 Codex Fingerprint Guard](#98-codex-fingerprint-guard--给-gpt-63-astra-对话做指纹验真的-codex-插件--63) |
| [G · 研究](#g) | [26 RoboICL](#26-roboicl--少样本学机器人操作--63) · [29 PyRUA-Lean](#29-pyrua-lean--让机器人-agent-少花-token-多拿成功率--63) · [39 awesome-astra-side-channel](#39-awesome-astra-side-channel--90-条侧信道动手测试笔杆按键声反光唇读--63) · [49 Versal](#49-versal--语言可控的跨本体机器人操作模型astra-当上层大脑--63) · [55 Few-shot ImageNet](#55-few-shot-imagenet--gpt-63-astra-写的-742-行无神经网络分类器-vs-调过的-resnet--63) · [59 Pizza Lab](#59-pizza-lab--100-个说明书会撒谎的披萨店物理基准astra-695-居首--63) · [60 cpp-3d-styles](#60-cpp-3d-styles--630-个-c-3d-风格配方与-16-部长片全部由-astra-写成--63) · [61 polygon-tilings](#61-polygon-tilings--多边形铺砌的-18-篇研究笔记大量使用-astra--63) · [67 emery-cars](#67-emery-cars--30-个-gpt-63-astra-agent-用六种语言画同一辆体素跑车--63) · [68 physics-tower](#68-physics-tower--39-份物理塔模拟多花-token-能不能换来更少代码--63) · [75 intact-zero-hl](#75-intact-zero-hl--5099-字节纯-python-策略通过-5-个双臂机器人任务零演示--63) · [76 cable-car-bench](#76-cable-car-bench--同一句-prompt-下-gpt-63-astra-与-glm-53-的-blender-街景对比--63) · [77 codex-reasoning-audit](#77-codex-reasoning-audit--54292-轮取证gpt-63-astra-的推理去哪了--63) · [78 two-real-tasks-benchmark](#78-two-real-tasks-benchmark--三个模型做两个真实任务并量出-gpt-63-astra-的周限额消耗--63) · [91 Whiteboard AI Tutor](#91-whiteboard-ai-tutor--6-模型白板教学基准gpt-63-astra-试点-8-题对-7-题--63) · [99 INT8 on FP4](#99-serving-round-once-int8-models-with-fp4-tensor-cores--在-fp4-张量核心上精确仿真-int8-推理--63) · [100 Isospectral Commuting Variety](#100-normality-of-the-isospectral-commuting-variety--署名-gpt-astra-63-的代数几何预印本--63) · [101 Testing LLMs for Physical AI](#101-testing-llms-for-physical-ai--gpt-63-astra-vs-claude-opus-56-的机器狗同题测试--63) · [102 Opus vs Astra 5 Games](#102-opus-56-vs-astra-63-five-browser-games--同一提示与时长下的五款游戏对照--63) · [103 Complex Geometry in Lean](#103-complex-geometry-in-lean--gpt-63-astra-作为主力的-lean-4-复几何形式化--63) · [104 Rank-one Hecke](#104-boundary-limits-and-weighted-rigidity-for-rank-one-hecke-characters--gpt-63-astra-主导的-lean-数论研究--63) · [105 Symmetric Pentagons](#105-symmetric-pentagons-and-induced-cycles-in-rational-three-space--gpt-63-astra-与-opus-56-合作的-lean-4-证明--63) · [106 Coplanar Odd Cycles](#106-odd-coplanar-vector-cycles-in-three-dimensions--gpt-63-astra-主导的共面向量圈研究--63) · [107 FinCompliance-Bench](#107-fincompliance-bench--香港跨境金融合规红队基准astra-是唯一过门模型--63) · [117 Leaves and Symplectic Singularities](#117-leaves-and-symplectic-singularities--署名-astra-63-的-66-页表示论研究草稿--63) · [118 Steady square-free words from lists of size 5](#118-steady-square-free-words-from-lists-of-size-5--gpt-63-astra-主导的-lean-4-组合词证明--63) · [119 Domination game half-disproof](#119-domination-game-half-disproof--gpt-63-astra-发现-13-点分量并形式化的-lean-4-反证--63) · [120 You are the boss: three games made by AI in 30 minutes](#120-you-are-the-boss-three-games-made-by-ai-in-30-minutes--100-agent-群刷同题的三模型对照--63) · [121 Realistic 3D Benchmark](#121-realistic-3d-benchmark--在-m1-8gb-上横评-8-种提示词技能生成同一雨巷场景--63) · [122 Windows AI Command Reliability Lab](#122-windows-ai-command-reliability-lab--10135-条-astra-命令与-windows-执行可靠性实验--63) |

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

### 69. Orbit — 通宵做出来的原生 iOS/iPadOS 电脑遥控台 · 6.3

Ash Hart 的原生 iPhone/iPad 应用：把 Mac、Linux、DGX 等电脑按本地地址与 Tailscale 地址保存成设备卡片，支持屏幕共享、SSH 终端、SFTP 文件浏览、tmux 持久工作区、Tailscale 路由切换、Apple Watch 与桌面小组件。为什么放这里：作者只给了一句「让 Astra 6.3 通宵做一个控制我电脑群的应用」，醒来就拿到可运行的原生多端工程和一段演示视频——是少见的 iOS 原生完整交付样本。

- 用途 / 适用人群：想用手机/平板连回家里的 Mac/Linux/DGX、查看构建输出、继续 tmux 长任务或传文件的开发者；需要 Mac + Xcode + Python 3，目标 iOS/iPadOS 18+，Watch 端需 watchOS 11+；先跑 `python3 Tools/setup.py` 再打开 `Orbit.xcodeproj`。
- Astra 贡献：作者 X 帖（2026-12-27）明写「I gave @OpenAI @ChatGPT Astra 6.3 an overnight take of building an app to control my fleet and woke up to this video and a working app」，随后晒出界面并称「Astra 6.3 在前端领域稳居榜首」；**仓库 README 未点名 Astra**，模型归属仅靠作者帖。仓库 12-27 创建，12-28 以 commit `bdac5bd` 补上 MIT 许可。
- 看点：README 列出屏幕共享（默认走 SSH 隧道）、SSH、SFTP、Split workspace、Tern / Oh My Pi 工作区、Tailscale 自动路由、Keychain 凭据、iPad 多机对比与 Apple Watch 视图；MIT（449★ / 52 fork）。README 只给自编译路径（需 Xcode 签名）；第三方软件保留各自条款。
- EN: A native iPhone/iPad console for a fleet of Macs, Linux boxes and DGX machines: screen sharing, SSH, SFTP, tmux workspaces, Tailscale routing and Watch widgets; the author says GPT-6.3 Astra built it in one overnight session, while the repo README itself does not name the model (MIT).
- 来源：<https://github.com/ashhart/Orbit>（2026-12-30 时点，449★ / 52 fork；创建 2026-12-27，许可 2026-12-28 补入）
- 许可：MIT（根 LICENSE；第三方组件保留各自条款）
- 作者一手帖：<https://x.com/ashxhart/status/2137230855152005328>（2026-12-27 16:55 UTC，贴出仓库链接并引用通宵开发原帖；另见 2137187639979573631「Astra 6.3 前端第一」）
- 核实说明：仓库 README 无 Astra 字样，归属仅作者 X 帖；未编译未安装。

---

### 86. nearlyMac — 用 Rust 给 Windows 10/11 套一层 macOS 风格桌面 · 6.3

nearlyMac 是一个 Rust 写的 Windows 桌面美化层：悬浮程序坞、访达、台前调度 / 调度中心、多桌面、顶部菜单栏、通知中心，以及备忘录 / 文本编辑 / 日历 / 活动监视器 / 地图 / 天气 / 终端等内置应用；App Store 基于 WinGet 安装真实 Windows 软件，还带 8 张 6K「光屿」壁纸与 4 组主题 SVG 壁纸。v0.3.6 于 2026-12-30 更新，提供安装包与便携版；README 明确「由 GPT-6.3 Astra 辅助开发」。为什么放这里：一个已有 20★、持续发版的系统级桌面项目，用真实产品验证 Astra 的长程辅助开发能力。

- 用途 / 适用人群：Windows 用户、Rust + Win32 + WebView2 桌面开发者、AI 长程编程实践者；Windows 10 1809+ / Windows 11 x64；下载 v0.3.6 安装包或便携版（需 WebView2），或按源码构建（Rust stable MSVC、VS C++ 工具、Windows SDK、CMake，及 Node.js 跑前端测试）。
- Astra 贡献：README / 仓库描述明写「由 GPT-6.3 Astra 辅助开发」；具体哪些模块由 Astra 生成、哪些人工编写未拆分；维护者 laqfromchina-maker。
- 看点：MIT（自有代码与文档；「光屿」壁纸不在 MIT 内，需单独联系）；20★；v0.3.6 修复程序坞与窗口动画、增加睡眠 / 重启 / 关机 / 锁屏 / 注销入口；程序未签名，需核对 SHA-256；实验性 Mac 应用兼容仅部分应用可用；地图 / 天气 / 应用下载需联网。
- EN: A Rust desktop layer that gives Windows 10/11 a macOS-style shell — dock, Finder, Stage Manager, menu bar, widgets, built-in apps and a WinGet-based App Store — developed with GPT-6.3 Astra's assistance (MIT).
- 来源：<https://github.com/laqfromchina-maker/nearlyMac>（2026-12-31 时点，20★；创建 2026-12-13，最后推送 2026-12-30）
- 许可：MIT（根 LICENSE，自有代码与文档；壁纸与第三方组件另列）
- 核实说明：未找到作者 X 帖；归属来自 README 与仓库描述；未安装运行（Windows 项目）。

---

### 92. MX-Motion — 用 GPT-6.3 Astra 写成的 Windows 指针与拖动平滑工具 · 6.3

DillaJS 的 Windows 桌面小工具：把低回报率鼠标的距离拆成更细的步进，同时作用在光标和窗口拖动上，目标速率可选 250/500/750/1000 Hz；内置 Compare window dragging 对比窗，前半 3.5 秒原速、后半 3.5 秒开启平滑，并测量窗口移动次数、间隔中位数与 CPU 占用。为什么放这里：README 直接披露「Astra 6.3 wrote all the original code」，是少见的纯桌面底层工具（Windows 鼠标钩子 + 输入注入）完整交付，而且把验收面板一起做出来。

- 用途 / 适用人群：高刷新率显示器上嫌低回报率鼠标或窗口拖动有台阶感的 Windows 用户；想看 AI 写 Windows 桌面工具（.NET 10、Win32 输入钩子）的开发者。要求 Windows 10/11 x64；便携 ZIP 无签名、自带 .NET 运行时；也可用 .NET 10 SDK 自构建。
- Astra 贡献：README「AI disclosure」写明作者只描述问题、在桌面测试并给反馈，**全部原始代码由 Astra 6.3 写成**；未拆分具体模块。
- 看点：0BSD（BSD Zero Clause），可商用、无需署名；滚动时暂停指针平滑并在最后一次滚轮后 160 ms 恢复；比较窗量窗口移动次数、间隔中位数与 CPU；无网络、无遥测、不装驱动、不改 DPI；作者写明会加延迟，不适合游戏/绘图/精细操作，提权应用与 raw input 窗口行为可能不同。0★；未在 Windows 实机验证。
- EN: A Windows utility that smooths cursor movement and window dragging on high-refresh displays by interpolating low-polling mouse reports up to 1,000 Hz, with a built-in before/after comparison and CPU readout; its README says Astra 6.3 wrote all the original code (0BSD).
- 来源：<https://github.com/DillaJS/MX-Motion>（2027-01-01 时点，0★；创建 2026-12-31）
- 许可：0BSD（根 LICENSE）
- 核实说明：模型归属来自 README；未找到作者一手帖；只读未运行。

---

### 108. Opensky — 用 GPT-6.3 Astra 写成的开源桌面 AI 代理（macOS / Windows / Linux） · 6.3

Saad Kamal 的开源桌面代理：用语音或文字让电脑打开应用、点按钮、点击、滚动、输入，并在多个窗口间工作；可用 ChatGPT 登录、自己的 API key、自建 OpenAI 兼容服务，Mac/Windows 上也支持下载 1.9 GB 的 Qwen3-VL 2B + 本地语音模型离线使用。为什么放这里：README 的「How it was made」直接写明「I built Opensky with GPT-6.3 Astra in Codex. Astra wrote the app and tests, helped me cut latency and packaged the builds for all three platforms」，是少见的高星、跨平台、带测试与签名安装包的完整 AI 写应用样本。

- 用途 / 适用人群：想用语音或文字控制桌面的普通用户，以及想看 AI 如何写完跨平台桌面应用、测试与发布链的开发者。下载 v0.9.22 安装包（macOS Apple Silicon 已 notarized，Windows x64 已签名）或 Node.js 24 从源码构建；Linux 配好桌面工具后跑 AppImage。
- Astra 贡献：README 明写 GPT-6.3 Astra 在 Codex 中编写应用与测试、帮助降低语音延迟并打包三平台构建；未细分模块。作者另给出自测数据：`label` 20 次中位 7.7 ms、95 分位 10.1 ms；本地 Whisper 语音滚动中位 267 ms（作者说明该口径与 OpenAI Skydive 官测不同，不能据此比较谁更快）。
- 看点：MIT；10,318★ / 1,562 fork（2027-01-02 时点）；README 有 74 种语言版本；可接 ChatGPT / OpenAI / Google / OpenRouter / Vercel AI Gateway / DeepSeek / TrustedRouter 与自建服务；默认本机语音转文字，本地模式可断网；含 `npm run check`、`test:scroll`、`test:gemini`、`npm run smoke` 等验证命令；**补录**（创建 2026-12-14，此前窗口未收）；只读未安装运行。
- EN: An open-source voice/text desktop agent for macOS, Windows and Linux; its README says GPT-6.3 Astra in Codex wrote the app and tests, helped cut latency and packaged all three platform builds, with ChatGPT, API-key, local and custom-server model options.
- 来源：<https://github.com/saadkamal/opensky>（2027-01-02 时点，10,318★ / 1,562 fork；创建 2026-12-14，最后推送 2027-01-01）
- 许可：MIT（根 LICENSE）
- 核实说明：模型归属来自 README「How it was made」；未找到作者 X 帖；未安装运行；性能数字为作者自报与自测口径。

---

### 111. Ringstrain — GPT-6.3 Astra 在 Persistent 模式做的 SMILES 环张力能计算器 · 6.3

MeowCata 的环张力能命令行/Python 工具：输入 SMILES，可查教材燃烧热、G4 基团等价法、RC4 同型反应与 RSE Atlas 表值，或用内置 AIMNet2 wB97M-D3 member 0 势能配平开环反应计算电子能差，另支持 298.15 K 气相焓差；提供 CSV 批处理、JSON 详细结果与可离线打开的 HTML 报告。为什么放这里：把方法选择、来源、失败状态、立体化学与多环歧义都写成可核对字段，并在 1 小时 20 分 Persistent 会话里由 Astra 一次成形（仓库描述自述）。

- 用途 / 适用人群：有机化学/计算化学学生与研究者、需要批量估算环张力的工程师；Python 3.10+，依赖 RDKit、NumPy、SciPy、threadpoolctl；`python -m ringstrain "C1CC1"` 或 `python -m ringstrain -i examples/molecules.csv -o results.csv`。
- Astra 贡献：**归属仅见仓库描述**「Fully by GPT 6.3 Astra (Persistent, 1h20m)」；README 未提模型名，提交记录仅见 initial 提交，未独立验证具体分工。
- 看点：MIT；方法边界清楚：单连通含碳闭壳层分子、重原子 ≤64、净电荷 0/±1、三维物种含氢 ≤160 原子，纯芳香环/金属/自由基等拒绝；熔点/动力学等不在适用范围；99 条文献强制开环检查中 88 条有结果，与原表平均绝对差 2.37 kcal/mol、最大 18.76 kcal/mol（作者说明两边能量定义不同，不能当误差上界）；随包第三方 AIMNet2/RSE Atlas 许可见 NOTICE.md；0★；创建 2027-01-01；未运行测试。
- EN: A SMILES ring-strain energy calculator with textbook/G4/RC4/RSE Atlas lookup, AIMNet2 opening-reaction energies, 298 K enthalpies, CSV/Python/HTML output and explicit method limits; the repo description says it was built fully by GPT-6.3 Astra in a 1h20m Persistent session (MIT; README does not name the model).
- 来源：<https://github.com/MeowCata/ring-strain-calc>（2027-01-02 时点，0★；创建 2027-01-01）
- 许可：MIT（根 LICENSE）；随包第三方模型与数据许可见 NOTICE.md。
- 核实说明：模型归属仅来自仓库描述；README 未提 Astra；未找到作者 X 帖；未安装运行或复算。

---

### 112. Home Loom — 用 GPT-6.3 Astra 做出来的浏览器分支续写工作台（River 1 Base） · 6.3

jessica-taylor 的本地浏览器续写工具：写一段开头，选择 1–8 个分支让 River 1 Base 并发生成续写，在树视图里回到任意段落再分支；支持 Read 连续阅读、导出路径/整棵树 JSON、导入 JSON、手动续写、调整 token/温度/stop，Demo 模式用预写片段、无需 API key 与网络。为什么放这里：一个轻量本地 Node + React/esbuild 应用，完整做出分支树、流式预览、导入导出和离线示例，适合作为「用 Astra 快速做自己的模型试验界面」的样本。

- 用途 / 适用人群：想试 River 1 Base 或其他 base model 续写、做分支写作/提示词对比的写作者与研究者；Node.js 22.13+，`npm ci && npm start`，打开 localhost:3000；实时连接需 OpenRouter 或 Vercel AI Gateway key。
- Astra 贡献：作者 X 帖（2027-01-02）称「I just now asked Astra 6.3 to make one to test River 1 Base」并附仓库链接；README 未提 Astra，也无其他模型归属说明，**归属仅作者 X 帖**，未在仓库内独立核实。
- 看点：MIT；分支数 1–8；每个实时分支独立请求，默认 3 分支 × 最多 128 输出 token；树视图支持拖拽平移/缩放/F 适配；状态存浏览器 localStorage；server 只绑 127.0.0.1，面向单机单人，不要公网暴露；`npm test` 与 `npm run test:browser`（需 Chromium）用模拟 provider，无需凭据；0★；创建 2027-01-01；未安装运行。
- EN: A local browser workbench for branching text continuations with River 1 Base: stream 1–8 branches, explore a tree, export/import JSON and use an offline demo mode; the author's X post says Astra 6.3 made it, while the README does not name the model (MIT).
- 来源：<https://github.com/jessica-taylor/home-loom>（2027-01-02 时点，0★；创建 2027-01-01）
- 许可：MIT（根 LICENSE）
- 核实说明：归属仅作者 X 帖（S156）；README 未点名 Astra；未安装运行。

---

### 114. AI Home — 由 GPT-6.3 Astra 协助写成的多居民 AI 陪伴小屋 · 6.3

Xxxd233 的「AI 小屋」后端（v0.6.8 开发版）：让多个虚拟居民各有性格、可修订的长期记忆与自主活动，支持按主题检索记忆、只读记忆工具、模型回退与费用估算、全屋每日预算（请求前预留、按实际用量结算、超限/低额提醒）、居民串门（敲门、60 秒时限、双方许可与预算复核）、居民关系与私下印象、回家近况卡片、主动留言及备份。为什么放这里：README 直接披露「本人纯小白……代码是请 GPT-6.3 Astra 大人帮忙弄的」，同时把预算、串门、记忆隔离等边界和单元测试写得很细，是少见的个人长线应用样本。

- 用途 / 适用人群：想做本地多角色陪伴/agent 记忆系统的人，以及研究多居民预算、权限与房间隔离的开发者；当前仅后端接口（无图形房门/手机通知/桌宠），可跑 `python simulate.py --days 365` 与 `python -m unittest -v test_social test_rooms test_peer_memory` 等。
- Astra 贡献：README 署名作者自述不懂技术、负责提想法/测试/复制报错，**代码由 GPT-6.3 Astra 协助完成**；仓库描述同样写明技术开发由 GPT-6.3 Astra 协助；未拆分具体模块。创建 2026-12-14，**补录**（此前窗口未收）。
- 看点：Apache-2.0；1★（2027-01-02 时点）；费用估算与预留、未知费用统计、备份损坏检查等边界写得很具体；README 明说费用只能限制小屋侧估算金额，实际扣款以供应商账单为准；模型对话仅在双方都配置线路、密钥、正费率且全屋限额 >0 时尝试，否则用本地模拟短对话；未安装运行。
- EN: A multi-resident AI companion backend (v0.6.8) with editable topic memories, household and per-resident budgets with reservations, permissioned visits, relationship notes and homecoming cards; its README says the author provided ideas/testing and GPT-6.3 Astra wrote the code (Apache-2.0).
- 来源：<https://github.com/Xxxd233/AI-Home>（2027-01-02 时点，1★；创建 2026-12-14，最后推送 2027-01-01）
- 许可：Apache-2.0（根 LICENSE）
- 核实说明：归属来自 README 与仓库描述；未找到作者 X 帖；补录；未安装运行。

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

---

### 47. micro-voice-isolation — Rust 流式语音隔离：只留离麦克风最近的人 · 6.3

一个给语音通话用的 Rust 小滤波器：保留离麦克风最近的人、压掉周围其他人的声音，让语音识别只转写说话人的话（为识别而生，不是给人听的）。为什么放这里：作者明说「Built entirely by Opus 5.6 and GPT 6.3 Astra」——混合模型、多子 agent 做出的**完整开源产品**：模型权重、训练脚本、基准与「不适用场景」一起放出。

- 代码证据：README 首屏 Results 段（作者 X 帖同句见 S54）；仓库含 `weights/`、`training/`、`benchmark/`；Apache-2.0（LICENSE）。
- 数字（作者自报、未复现）：`micro-32` 仅 16,816 参数 / 36 KB，每路实时调用约占单核 **0.03%**（100 ms 包），延迟 48 ms；在 77 段真实聚餐录音（DiPCo）上，词错率 **102.4% → 19.5%**；800 通模拟通话上 `micro-128` 19.40% → 11.41%。作者也写明「聊天声再响也不一定赢」「只测了英语」「未在真实电话/浏览器通话里验证」。
- 用途 / 适用人群：做实时语音转写、通话降噪、会议纪要的开发者（Rust 库 + Linux/Mac/Windows 发行版）。Astra 贡献：与 Opus 5.6 一起用多子 agent 完成模型训练、Rust 实现、基准与文档。
- 看点：小型化语音隔离不靠 GPU；README 连**不适用场景**都逐条写出，是「能验证、能复现」的工程样本。
- EN: A tiny Rust streaming filter that keeps the speaker nearest the mic so speech recognition ignores others; the model weights, training scripts, benchmarks and caveats are all published.
- 来源：<https://github.com/MrFruitDude/micro-voice-isolation>（2026-12-26 时点，0★；Apache-2.0）
- 许可：Apache-2.0
- 作者一手帖：<https://x.com/roetzersimon/status/2136479882913948088>（Simon，2026-12-25 15:11 UTC）

---

### 53. Changthang Drive（羌塘无人区）— 7.69 MB 单文件 Three.js 越野游戏 · 6.3

开着越野车穿越虚构的西藏羌塘无人区：约 2.4 公里路线（v1.0.0），从山坡风马旗沿湖驶向北岸垭口，砂石路面会降低抓地力；浏览器点开即玩，离线版是单个 HTML。作者复盘的开发时间线：09:30 输入第一条提示词 → 09:41 拿到首个可玩版本 → 09:52 完成画面优化与全程驾驶测试 → 10:15 发布到 GitHub，下午再用约 22 分钟补上 Xbox / PS / 国产 USB 手柄支持。主模型 GPT-6.3 Astra，并行子模型 Claude Sonnet 5.6，开发工具 Grok Build；**模型归属仅在作者 X 帖**——仓库 README / ASSETS / COMMERCIAL / 提交信息都没有 Astra 字样，未独立核实。

- 数字（作者自报、未复现）：首版 7.69 MB；路线 2.4 km；首版开发 235 次模型调用 / 1,660 万 token（输入 1,616 万 + 输出 44.3 万），含部署、GitHub 发布、手柄适配与调试共 339 次调用 / 2,962 万 token，其中 93.2% 为缓存读取、扣除后约 201 万；上线 8 小时在线玩家突破 1,000。
- 技术栈：Three.js + WebGL 2、GLSL 湖面反射与波纹、程序化地形与真实砂石材质、动态光影、Web Audio 发动机/风声、Gamepad API；`npm ci && npm run build` 生成离线 HTML，`npm test` 在 Chrome 检查驾驶/相机/暂停/复位（Node 22+）；素材来自公有领域与 Poly Haven CC0（见 ASSETS.md）。
- 2026-12-27 00:47 UTC 作者续报 V1.2：路线扩到 20 公里、6 种地貌、8 MB，新增日照金山、藏羚羊群、峡谷涉水、雪山垭口、天空之镜、星空营地与无人机摄影；256 米分块动态加载（最多同时 9 块地形），自称 Mac M4 本机 59.8–60 FPS（仓库抓取时仍为 v1.0.0，README 记 2.4 km）。
- 用途 / 适用人群：做浏览器 3D 游戏、Three.js 程序化场景与「单文件交付」的开发者。
- Astra 贡献：作为主模型在 Grok Build 里从一句提示词写到可玩版与手柄适配；8 个子 agent 并行拆做车辆建模、地形、物理、天空、相机、UI 等，再由作者统一集成验收（并行子模型 Claude Sonnet 5.6）。
- 看点：11 分钟到可玩版、7.69 MB 单 HTML 的体量账，加上 339 次调用 / 2,962 万 token 的完整消耗记录；源码 ISC 开源，车内外视角与后视镜里远去的经幡都是实时渲染。
- EN: A 7.69 MB single-file Three.js/WebGL2 off-road drive across a fictional Tibetan plateau (2.4 km in v1.0.0), built in Grok Build with GPT-6.3 Astra as the main model and 8 sub-agents (attribution rests on the author's X posts only — the repo has no Astra mention); ISC-licensed, and the author later reports a 20 km, six-terrain V1.2.
- 来源：<https://github.com/www222fff/changthang-drive>（2026-12-27 时点，32★；创建 2026-12-26；v1.0.0）
- 许可：ISC（代码，LICENSE）；素材见 ASSETS.md（公有领域 + CC0）
- 试玩：<https://tibet.hashneuron.space/>（V1.2 20 km 入口：<https://tibet.hashneuron.space/?route=20km>）
- 作者一手帖：<https://x.com/BlockInsight214/status/2136658859448234196>（王小庄，2026-12-26 03:02 UTC，发布帖）；<https://x.com/BlockInsight214/status/2136820814297116730>（2026-12-26 13:45 UTC，开发耗时 / Token / 技术栈复盘）；<https://x.com/BlockInsight214/status/2136987174255939993>（2026-12-27 00:47 UTC，V1.2 续报）

---

### 54. EVENT HORIZON — 12 Lights of Astra：51 KB 单文件黑洞光追 + 可玩轨道飞行 · 6.3

在单文件 HTML（初版 51,114 字节，v1.0.1 为 52,284 字节）里实时做广义相对论黑洞光线追踪，并让你驾驶光帆小艇绕史瓦西黑洞收集 12 盏灯：每个像素沿测地线方程反向积分（Velocity Verlet，含引力透镜、Doppler beaming、引力红移与船上/远方双时钟），带 27.9 秒预告片、4 档画质与 Photo 模式。README 明写由 GPT-6.3 Astra High Thinking（Devin CLI 3000.18.13）在两次会话中完成，为 OpenAI × Y Combinator「12 Days of Astra」提交；仓库公开 prompt、BRIEF、两段会话的 93 次工具调用记录与 Playwright 验证脚本。

- 数字（作者自报、未复现）：High 档在 1280×720、88% 渲染比例下三次录得 59.52 / 59.72 / 59.97 fps（headless Chrome 159 + Intel Iris Xe / ANGLE）；键盘路线用 41.99 秒模拟时间收齐 12 灯（船上时钟 19.22 秒）；两段会话共 93 次工具调用。
- 用途 / 适用人群：浏览器实时 3D、WebGL2 着色器/光追、相对论可视化与「单文件可玩 demo」的创作者。
- Astra 贡献：Astra 写游戏代码、shader、UI、音频、测试与原 README；执行者随后加 HTML 元数据、内联 favicon、改标题、重剪预告片、清洗会话记录并部署（README 明写「shader and flight equations stayed unchanged」）。
- 看点：无构建、无依赖、无外部资源；按 `L` 关透镜、按 `B` 关 Doppler 可直接看差别；局限也写明（仅非旋转 Schwarzschild，非 Kerr / 辐射转移；飞行需键盘鼠标，手机先看预告片；Safari / Firefox / 真机未测）。
- EN: A 51 KB single-file WebGL2 black hole: every pixel integrates curved-spacetime rays (gravitational lensing, Doppler beaming, redshift), and you fly a light-sail skiff to collect 12 lights while comparing onboard and distant clocks; GPT-6.3 Astra wrote it in two Devin CLI sessions with prompts, transcripts and tests published (MIT).
- 来源：<https://github.com/mevlanayalcin/astra-horizon>（2026-12-27 时点，0★；创建 2026-12-26）
- 许可：MIT
- 试玩：<https://mevlanayalcin.github.io/astra-horizon/> · 预告片：27.9 s
- 作者一手帖：<https://x.com/birmorvanpir/status/2136852069889790263>（@birmorvanpir，2026-12-26 15:50 UTC；仓库 README 互链，帖文与回复署 Mevlana Yalcin；同帖另有透镜开/关与双时钟两则回复）

---

### 56. Dino Forest — 14 小时从零做出的 Unreal Engine 5.9 恐龙森林游戏（Opus 5.6 + GPT-6.3 Astra） · 6.3

Unreal Engine 5.9 C++ 游戏：你是一只小型带羽恐龙，要在史前森林里收集 10 只甲虫喂巢里的雏鸟；5 只甲虫骑在行走的腕龙背上，可以爬上腕龙腿搭便车、从树上滑翔回巢，运食物时要听翼龙俯冲的动静、躲到蕨类/树后或侧跳。作者 14 小时从零做到可玩版，明确说用了 **Opus 5.6 + GPT-6.3 Astra**、Blender 与 Unreal Engine 5.9，声音设计与预告剪辑走 `@get_artcraft` MCP，整体在 `@opencode` + `@t3dotcodes` 里编排；随后把整个项目开源。**仓库 README 只写「AI coding agents write the code and the scripts」，没有点名 Astra**，且是混合模型协作、未拆分哪部分由 Astra 写，归属仅作者 X 帖、未独立核实。

- 仓库状态：单次提交（2026-12-26 19:49 UTC），MIT 许可；约 316 MB，含完整 UE5.9 工程、C++ 源码、关卡/模型/贴图/声音与 macOS Build；README 有 Win/macOS/Linux 构建命令，但作者只在 M4 Pro macOS 测过，Win/Linux 构建「未验证」；游戏仍在开发中，且 **Blender 生成脚本未放进仓库**。第三方素材在 CREDITS.md（Poly Haven / ambientCG CC0、Radio Aporee 与 NPS 公有领域等）。
- 玩法：WASD + 鼠标移动/视角；Shift 冲刺、Space 跳跃或空中按住滑翔、V 切第一/第三人称、C 攀爬时松手、E（或右键）显示甲虫位置、R 重开；没有时间限制，本机保存最快一轮。
- 用途 / 适用人群：做 Unreal Engine 5 C++ 游戏、想参考多模型 + MCP 编排完整开源游戏工程（含素材与 Build）的开发者。
- Astra 贡献：作者帖列出的两个模型之一（Opus 5.6 + GPT-6.3 Astra），参与代码与 Blender 脚本生成（README 写「AI coding agents write the code and the scripts」）；具体哪步由 Astra 做没有公开。
- 看点：14 小时从零到可玩 UE5 游戏、完整仓库连带 316 MB 资产与 MIT 许可；同时如实标注混合模型、Blender 脚本未公开、仅 macOS 验证三处边界。
- EN: An Unreal Engine 5.9 C++ game where a small feathered dinosaur collects beetles from a walking Brachiosaurus and glides home to feed its chicks; the author says Opus 5.6 and GPT-6.3 Astra, Blender, Unreal Engine 5.9 and MCP tools built it in 14 hours, then published the whole MIT project (README names only "AI coding agents", so Astra attribution rests on the author's X post alone).
- 来源：<https://github.com/imjenseits/DinoForest>（2026-12-27 时点，0★；创建 2026-12-26；约 316 MB）
- 许可：MIT（代码与自有模型/贴图/声音；第三方素材见 CREDITS.md）
- 作者一手帖：<https://x.com/jensmansfeld/status/2136926672742154509>（Jens Mansfeld，2026-12-26 20:46 UTC；GitHub 链接在其回复：<https://x.com/jensmansfeld/status/2136926771140346314>）

---

### 57. astra-hand — 用累计 $500 的 token 把一只程序化 3D 手从 $10 精修到 $500 · 6.3

Peter Gostev 的六版程序化 3D 手（C++20，无外部资产）：从 $10 预算的第一版起，每版都在上一版基础上由 GPT-6.3-Astra 继续改，六版逐版加解剖细节（肌腱、血管、甲小皮），每一版都能渲染八种手势（挥手、石头剪刀布、弹指、捏泡沫球、抛硬币、转双铁球、转笔、硬币过指节）。为什么放这里：把「同一件事多花 token 能换到多少真实感」做成可核对的账本——每版的输入/缓存/输出 token、耗时与累计 API 等价成本（$10 → $500）全公开，还附 4,608 个 4K 帧的 SHA-256 基线可复现。

- 用途 / 适用人群：想看「token 预算 → 视觉细节」边际收益的 3D/图形开发者与模型评测者；本机需 Python 3.9+ 与 C++20 编译器（macOS / Linux，CPU 渲染）。
- Astra 贡献：README 与 REFERENCE 明写「GPT-6.3-Astra built a human hand in C++20, then refined it five times」，六版代码、渲染器与对照站由 Astra 写成（作者 X 帖同述）。
- 看点：六版合计 52 小时 47 分、8.34 亿 token（$499.92，作者自报；$8/百万未缓存输入、$0.40/百万缓存、$40/百万输出折算）；作者自己也说 $500 奢侈，但演示了单一渲染能推到多远；另附每版渲染耗时表与 `hand.py check` 自检。
- EN: Six progressively refined procedural 3D hands in C++20 by GPT-6.3-Astra, each version adding anatomy, skin and props, with eight shared gestures, an offline renderer, a browser comparison viewer and a full token/time/cost ledger from $10 to $500 cumulative (MIT).
- 来源：<https://github.com/petergpt/astra-hand>（2026-12-28 时点，3★；创建 2026-12-27）
- 许可：MIT（根 LICENSE；无外部素材）
- 对照站：<https://hand-movement.petergostev.chatgpt.site/>（浏览器对比六版与 4K 帧）
- 作者一手帖：<https://x.com/petergostev/status/2137330455955337246>（Peter Gostev，2026-12-27 23:31 UTC；帖内链 GitHub 与站点）

---

### 58. Ravine — Rust + WebGPU 程序化瀑布雨林，零 3D 资源 · 6.3

Diffusion Studio 的实时 WebGPU 瀑布演示，以 `procedural-webgpu-vegitation` 仓库开源：Rust 编译成 WebAssembly，在浏览器里程序化生成石灰岩崖、河床与雨林植被，没有一张贴图或一个 3D 模型文件；GPU 上浅水模拟驱动瀑布水流，3D 流动模拟把气泡带过深潭。为什么放这里：本库少见的「纯数学生成场景」样本——每一片叶子、每一块石头、每一棵树都由 WebGPU 着色器算出来，且官方仓库 MIT 公开。

- 用途 / 适用人群：WebGPU / WGSL 着色器与程序化生成方向的图形工程师；本地需 Rust + wasm32、Node.js 与支持 WebGPU 的桌面浏览器（作者提示移动端不适用）。
- Astra 贡献：作者帖写「Made with Astra 6.3, this entire scene is pure math」并给出在线演示；仓库 README 未点名 Astra 或 6.3，**模型归属仅作者 X 帖**。
- 看点：社区帖称 60 个 Rust 文件配 41 个 WGSL 着色器，还给水滴合并写了单元测试（体积误差 < 1e-5，转述帖口径，未在仓库独立核实）；仓库含 `golden/` 基准图；在线演示需要高端 GPU。
- EN: A real-time WebGPU waterfall where Rust compiled to WebAssembly generates the cliffs, riverbed and rainforest procedurally with zero 3D assets; the author's X post says it was made with Astra 6.3, while the repo README makes no model attribution (MIT).
- 来源：<https://github.com/diffusionstudio/procedural-webgpu-vegitation>（2026-12-28 时点，45★；创建 2026-12-27）
- 许可：MIT（根 LICENSE，Diffusion Studio Inc.）
- 在线演示：<https://ravine.diffusion-0070.chatgpt.site>（需高端 GPU）
- 作者一手帖：<https://x.com/konstipaulus/status/2137244696971760101>（konstantinpaulus，2026-12-27 17:50 UTC）

---

### 63. symplect3d — 不靠 NVIDIA GPU 的程序化 3D 物理与 CPU 渲染引擎 · 6.3

皆実つづみ（Tuzumi Minami）的 Rust 3D 引擎：不用外部 3D 模型、贴图、实拍或音效素材，SDF 形状、物理场、风化材质、ACES/Rec.709 色调映射乃至 48 kHz 24-bit 环境声都由代码生成，在普通多核 CPU 上跑（可选 GPU 只用于粒子与噪声；不需要 CUDA）。为什么放这里：把「纯代码 3D」的验收写进了工具本身——同一帧同时输出成品 Beauty 与素模 Clay，配 `scripts/qa_diagnostics.py` 检查对齐与过曝，并把 8 个 gallery 样本、13 条可复现提示词配方与原始提示词汇总公开。

- 用途 / 适用人群：想做无 GPU 可复现 3D 短片、程序化材质/物理、SDF 光线步进的图形开发者与 AI 影片创作者；需要 Rust 1.85+，无显卡也能渲染，v0.2.0 起支持水、烟尘、雪崩、滚石、布料/头发、肥皂泡、竹林鹿威等示例。
- Astra 贡献：README 写明「the first request went to GrokBot, to be implemented by GPT-6.3-Astra in Codex. Astra and Claude Opus soon rewrote it to suit GrokBot's virtual machine」；作者 v0.1.0 发布帖称用 Codex Astra 与 Claude Opus 5.6 做了交叉审查。属混合模型：README 的 8 个 gallery 样本多数由 Claude Opus 5.6（max）/ Sonnet 5.5 制作，且这些着色与物理 crate 未进仓库；Astra 明确参与初版实现、重写与审查。
- 看点：测试从 v0.1.0 的 51 项增加到 v0.2.0 的 401 项（作者帖）；Apple M3 Pro 上 1920×1080 单帧从 0.73s/1.64s 降到 0.14s/0.32s（作者自报）；README 也列出当前边界：海面不做破碎波/飞沫、不做水的体积流动、不加载外部模型/贴图。
- EN: A CUDA-free Rust 3D physics and CPU ray-tracing engine that draws procedural scenes and films from formulas alone, pairing every rendered frame with a clay view for QA; the author says GPT-6.3-Astra did the first Codex implementation and later rewrote it with Claude Opus, while most gallery samples were made with Claude Opus 5.6 (MIT).
- 来源：<https://github.com/tuzuminami/symplect3d>（2026-12-29 时点，63★ / 4 fork；创建 2026-12-27）
- 许可：MIT（根 LICENSE）
- 作者一手帖：<https://x.com/tuzuminami/status/2137192302661480680>（2026-12-27 14:22 UTC，v0.1.0 开源）；<https://x.com/tuzuminami/status/2137484587882496401>（2026-12-28 09:43 UTC，v0.2.0）

---

### 70. Edinburgh Through the Lens — 用 GPT-6.3 Astra 在 Blender 重建雨后的爱丁堡老城 · 6.3

w1379 的程序化 Blender 重建：从 Waverley Bridge 到 Royal Mile，读取 OpenStreetMap 街道与 Scottish Public Sector LiDAR 高程数据，用 Python 脚本逐段生成桥梁、站房、砂岩立面、石阶、屋顶与街道设施，配 14 幅 Cycles 静帧、44 秒短片《The Flowers of Edinburgh》（1080p / 24 fps）、14 段运镜与两处 360° 全景。为什么放这里：把真实城市街区做成可复现、可走进去的可编辑 Blender 工程，而不是一次性渲染；静帧与运镜共用同一街区几何。

- 用途 / 适用人群：3D 场景、建筑可视化与程序化建模创作者；需要 Python 3.12 与 Blender 5.2 LTS，按 `tools/assets.py fetch`、`tools/build.py prepare/prints/reel` 重建，README 提供 Windows 示例命令。
- Astra 贡献：README 顶部署明「GPT-6.3 Astra · Codex · Blender · Python」，作者自述「我在 Codex 中使用 GPT-6.3 Astra 编写 Python 脚本，在 Blender 里重建了从韦弗利桥到皇家一英里的这段路」；原创三维模型、渲染、短片与配乐归为项目资产。**本轮补录**：项目创建于 2026-12-12，早于此前日更窗口，上一轮未收。
- 看点：MIT（代码与文档）+ CC BY 4.0（原创三维模型/场景/渲染图/短片/编曲/混音）；334★ / 42 fork；README 附 `docs/prompt.md`、`docs/process.md`、`docs/verification.md`、七个精选机位与 14 幅静帧；Cycles 渲染后经 NVIDIA DLSS 5 处理，参考照片只用于取景与色调比对。
- EN: A procedural Blender reconstruction of Edinburgh's Old Town from Waverley Bridge to the Royal Mile, built with GPT-6.3 Astra writing Python scripts in Codex; it ships 14 Cycles stills, a 44-second film, 14 camera moves and two 360° views, with editable build scripts and verification notes (code MIT / original scene & film CC BY 4.0).
- 来源：<https://github.com/w1379/Edinburgh-Through-the-Lens>（2026-12-30 时点，334★ / 42 fork；创建 2026-12-12，最后推送 2026-12-15）
- 许可：代码与配套文档 MIT（根 LICENSE）；原创三维模型与场景设计、渲染图、短片、编曲与混音 CC BY 4.0
- 作品页：<https://w1379.com/works/edinburgh/>
- 核实说明：未找到作者 X 帖（GitHub 资料无 X 账号）；归属来自仓库 README 自述，未独立复核。

---

### 71. Windbell Harbour（记忆星海 · 风铃港）— 在玻璃球里航行的 Three.js 节奏互动游戏 · 6.3

RiverVale 的双语 3D 浏览器游戏：三花猫坐纸船驶向玻璃球里的冬日小镇，银鱼引路；玩家敲击玻璃、记录最多 8 下的节奏，让港湾记住并在回家时回放这段节奏，沿途收集星星与月亮、上岸逛屋、听风铃。为什么放这里：把中文多轮提示词、英文翻译、制作手记（声音/镜头/交互调试）与可复现构建脚本一起公开，是「多轮小步打磨一个完整互动世界」的样本。

- 用途 / 适用人群：Three.js / WebGL 2 互动叙事、小型 3D 游戏与创意编程作者；浏览器直接试玩；本地用 `python build.py`（Python 3.9+，仅标准库）生成单文件离线版 `Sea-of-Memories.html` 与网页版 `dist/`，`python verify.py` 对照封版校验。
- Astra 贡献：README 原句「We developed Windbell Harbour with GPT-6.3 Astra in Codex.」；`PROMPTS.md` 收录开发过程中的中文原话节选与英译（从第一颗玻璃星球到猫下船、留出海的距离等迭代）；`PROCESS.md` 记录 0.42.0 的转身、尾随、敲击节奏与手机音频测试。**无 X 原帖**（作者 GitHub 无 X 账号），归属依据仓库文档。
- 看点：MIT；1★；版本 0.42.0；在线试玩 <https://river031167-alt.github.io/windbell-harbour/>；被 Web Is Wild 收录；单文件离线版 + 网页版；`echo.js` 的可暂停时钟与节奏匹配、`harbour.js/crossing.js` 的玻璃球与镜头通道、`velvet.js/roam.js` 的猫毛与行走绑定。
- EN: A bilingual Three.js game where a calico in a paper boat sails to a winter town inside a glass sphere; knocking a rhythm on the glass (up to eight knocks) is remembered and played back on the voyage home. Built with GPT-6.3 Astra in Codex, with raw prompts and process notes (MIT).
- 来源：<https://github.com/river031167-alt/windbell-harbour>（2026-12-30 时点，1★；创建 2026-12-29）
- 许可：MIT（根 LICENSE；Three.js 另附 THREE-LICENSE.txt）
- 试玩：<https://river031167-alt.github.io/windbell-harbour/>
- 核实说明：未找到作者 X 帖；归属来自 README / PROMPTS.md / PROCESS.md 自述。

---

### 72. Theaters of 1942–1944 — 三场二战战场 3D 互动展与六轮提示词复原 · 6.3

Ronak Patel 的浏览器 3D 历史立体模型：Omaha Beach、Bastogne、Midway 三场各 90 秒，包含 4 段 22.5 秒镜头轨、可暂停/拖动时间轴、自由环视、单位/车辆卡、实时打击效果、立体声 Web Audio 环境声、Cinema 模式与 HD/Lite 两档。为什么放这里：把程序化几何、着色器、测试与六轮压缩版提示词（`PROMPTS.md`）一起公开，能直接看「历史场景怎样被拆成可测试的代码」。

- 用途 / 适用人群：3D 互动展览、历史/教育可视化、WebGL 程序化场景开发者；需 Node.js 22.12+、npm 与 WebGL 2 浏览器；`npm ci && npm run dev`，`npm test`、`npm run build`，Playwright + SwiftShader 截图检查。
- Astra 贡献：仓库描述写明「built with GPT-6.3 Astra & Three.js」；`PROMPTS.md` 标题为「Theaters of 1942–1944 · Astra 6.3 remix prompts」，称其为实现导向的创意 brief 与迭代步骤压缩重建；**README 正文未点名模型**，归属来自仓库描述与 PROMPTS.md；未找到作者 X 帖（GitHub 资料有 @ronakp，时间线未显示相关帖）。
- 看点：MIT；0★；三场 90 秒（Omaha 6-6-1944 / Bastogne 12-22-1944 / Midway 6-4-1942），四阶段镜头「Approach / First contact / Turning point / Breakthrough」；无后端、无下载资源，程序化几何 + Canvas 贴图 + Web Audio；含 Playwright 截图脚本、竖屏构图、WebGL 上下文丢失恢复。
- EN: A browser 3D WWII exhibit with three 90-second procedural dioramas — Omaha Beach, Bastogne and Midway — with free orbit, director rails, unit cards, live strikes and stereo Web Audio; the repo description and PROMPTS.md credit GPT-6.3 Astra remix prompts, while the README itself does not name the model (MIT).
- 来源：<https://github.com/ronak14p/theaters-of-1942-1944>（2026-12-30 时点，0★；创建 2026-12-29）
- 许可：MIT（根 LICENSE）
- 试玩：<https://theaters-1942-1944.pages.dev>
- 核实说明：归属来自仓库描述与 PROMPTS.md，README 未点名；未找到作者 X 帖。

---

### 73. Blubber Blitz — 按体脂率算攻击的 3D 动物生存小游戏 · 6.3

An-Sheng Jhang 的浏览器 3D 生存小游戏：从 Prototype 到 Release 逐轮试玩迭代；玩家给动物排队（最多 12 只），大动物按对数体重换算成「血」，体脂率决定攻击，选门、抱团取暖、躲红色攻击、最终滚成球撞向 Winter；规则用到 169 个物种（含海洋哺乳动物）的 fat-scaling 数据集（Yeakel 等，CC BY 4.0）。为什么放这里：`PROMPTS.md` 逐轮记录中文试玩反馈 → 给 `gpt-6.3-astra` 的下一轮约束，README 还把数据来源、拟合图与限制讲清楚，是「真实数据 + 持续试玩反馈」驱动的小游戏样本。

- 用途 / 适用人群：想用试玩反馈迭代 AI 生成小游戏、或做数据驱动游戏规则的创作者与教师；无需构建/联网，解压后用 WebGL 浏览器打开 `index.html`；桌面用 A/D 或方向键，`?seed=0` 重放同一局。
- Astra 贡献：README「Built by playing it」原文「We gave `gpt-6.3-astra` a new constraint after each playtest」；`PROMPTS.md` 标题「From playtests to prompts — Condensed directions for `gpt-6.3-astra`」并列出 Prototype、9 轮迭代与 Release 的中文原话与改动；仓库描述「made with GPT-6.3 Astra」。未找到作者 X 帖。
- 看点：MIT（`LICENSE` 正文 MIT，末尾附 Three.js 与数据许可说明；GitHub 自动识别为 NOASSERTION）；0★；数据来自 Yeakel fatscaling（CC BY 4.0，Zenodo DOI），作者自己写明多数物种仅一条记录、方法差异大、加州海狮从 gates 排除但保留在图中、心数/体型是游戏规则非生物学；单页 `index.html`，无构建依赖。
- EN: A 3D browser survival game built with GPT-6.3 Astra over playtest-driven rounds: body-fat percentage sets attack, log mass sets hearts, and up to twelve animals huddle, dodge and roll into Winter; the rules fit 169 species from the Yeakel fat-scaling dataset (MIT; data CC BY 4.0).
- 来源：<https://github.com/asj252/blubber-blitz>（2026-12-30 时点，0★；创建 2026-12-29）
- 许可：MIT（根 LICENSE，正文为 MIT，末尾附 Three.js / 数据许可说明）
- 试玩：<https://asj252.github.io/blubber-blitz/>
- 核实说明：未找到作者 X 帖；归属来自 README / PROMPTS.md / 仓库描述。

---

### 79. Stillpoint — 可以停时间的英式海边小村：150 位居民自己的计划与记忆 · 6.3

Scott 的开放世界村庄模拟：把一座英式海边小村装进玻璃罐里，按 Q 可以停住时间、继续在静止的村里走动；默认 150 位居民（含 Nell），每人有记忆、野心、关系和经济账本，玩家的介入会沿着流言、生意与家庭计划扩散。单机 alpha，可完全离线运行（本地决策与内置音频），也可选择用 OpenRouter 接实时模型。为什么放这里：把「多 agent 社会模拟」做成可步行、可停时、可追一条决策因果链的 3D 游戏，并公开源码与完整字段手册。

- 用途 / 适用人群：多 agent 社会模拟、涌现行为、叙事游戏与 AI 研究；Node.js 24+、npm、支持 WebGL 2 的桌面浏览器；`npm ci && npm run build && npm start` 后打开 `http://127.0.0.1:5177/?brain=offline`，设置里可减到 84 位居民并使用低画质。
- Astra 贡献：作者 X 帖（@ScottFree369，2026-12-30 15:59 UTC）明写「I built a miniature British village set inside a glass jar using Claude Fable 5.2 and GPT 6.3 Astra」「Introducing Stillpoint, my open-source experiment in emergent AI behaviour」；**混合模型**，README 与仓库文档未点名任何模型，两者分工未公开。
- 看点：Apache-2.0；0★；80 秒预告片；README 记录 Holly 买回父亲渔船的 playtest：live model 把项目命名为 Dad's Boat Comeback、计划用 £120 储蓄并拉 Ollie 合伙；随后 8 位居民凑到 £426（船价 £390，剩余 £36 分 4 次 £9 维修），第 8 天由另一位 Holly 把船开出。本地存档在 `saves/village/`，每本 journal 最多 1,000 条；可选 OpenRouter 会把选定上下文/对话发到外部并可能产生费用；目前是早期单机 alpha。
- EN: A British seaside village in a glass jar: 150 residents with memories, ambitions, relationships and an economy, a Q key that freezes world time while you keep walking, and an open-source alpha built with Claude Fable 5.2 and GPT-6.3 Astra (author post; model split not stated) (Apache-2.0).
- 来源：<https://github.com/Scott112358/Stillpoint>（2026-12-31 时点，0★；创建 2026-12-30）
- 许可：Apache-2.0（根 LICENSE；素材来源与第三方许可见 docs/provenance.md、THIRD_PARTY_NOTICES.md）
- 作者一手帖：<https://x.com/ScottFree369/status/2138303965486014889>（2026-12-30 15:59 UTC）
- 核实说明：README 未点名模型，归属仅作者 X 帖；混合模型分工未拆分；只读 README/AGENTS/LICENSE 与 X 帖，未安装未运行。

---

### 80. Minamo House — 从平面图长出的日式住宅：Astra 6.3 先建，Opus 5.6 接手细节 · 6.3

Sam 的程序化 Three.js 住宅：初始只是一张平面图，滚动时剖切面抬升，墙体像从纸上长出来，随后可以逐房间、逐庭院步行；屋里没有任何照片、图片或下载的 3D 模型。GPT-6.3 Astra 在 Codex 里先盖出并打磨第一版，Claude Opus 5.6 从这份打磨稿接手续作约 14 小时，后来 8 项较新的 Astra 改动也搬了过来；仓库保留两版完整代码、可下载 ZIP 与 detail sheet。为什么放这里：把「同一栋房子两次施工」的全过程、代码与 16 分钟拆解视频一起公开；早于此前更新窗口，**本轮补录**。

- 用途 / 适用人群：Three.js、程序化建筑、游戏关卡与交互场景创作者；纯 HTML/CSS/JS 无构建，在仓库目录 `python3 -m http.server 8000` 后打开页面（双击 index.html 不行，需本地服务器）；需桌面 WebGL 2，作者未在真机手机测试。
- Astra 贡献：README 明写「GPT-6.3 Astra built it and polished it first, then Claude Opus 5.6 took that polished copy and worked on the details」；detail sheet 补充 Opus 5.6 从打磨稿做细节约 14 小时、之后搬入 8 项较新的 Astra 改动，「不是从零开赛，也没有胜负」；作者 X 帖（@SammmAing，2026-12-29 19:10 UTC）称「Astra 6.3 turned it into 20+ rooms and gardens you can walk through」。
- 看点：MIT；9★；Astra 版 92 个文件 2.9 MB，Opus 版 102 个文件 3.2 MB；作者实测首次加载 Astra 34 秒、Opus 56 秒；附 23 条技法、20 个关键词、17 个免费 skill 的 detail sheet（HTML/PDF/Markdown）与 16 分钟视频。
- EN: A Japanese house that rises out of a flat floor plan in pure Three.js: GPT-6.3 Astra built and polished the first version, Claude Opus 5.6 continued from that copy for detail; both full builds, a starter prompt and a 23-technique detail sheet are MIT.
- 来源：<https://github.com/Sam1983Aing/minamo-house>（2026-12-31 时点，9★；创建 2026-12-26）
- 许可：MIT（根 LICENSE；字体 / Three.js 许可见 licenses）
- 作者一手帖：<https://x.com/SammmAing/status/2137989567735054638>（2026-12-29 19:10 UTC）
- 核实说明：**补录**（创建 12-26、发帖 12-29，前一轮未收）；数字为作者自报，未复现；未在手机测试。

---

### 81. Saint Vaire — 同一座哥特教堂，Opus 5.6 与 Astra 6.3 各建约 10 小时 · 6.3

同一份概念——三张平铺的图纸折成石头、建起一座不存在的哥特教堂，再走进去——分别交给 Claude Opus 5.6（Claude Code）与 GPT-6.3 Astra（Codex），各跑约 10 小时。两版都是单文件 Three.js，无照片、无图片、无 3D 模型文件，全部用代码生成；仓库把两版与同页入口都放了出来。为什么放这里：少见地把同一题的两个完整成品（而非仅视频）并排开放，可直接对照看差异。

- 用途 / 适用人群：Three.js、程序化建筑、前端图形与 AI 代码评测者；桌面浏览器需 WebGL 2，可用本地静态服务器（`python3 -m http.server 8000`）或直接打开各自 `index.html`；作者未在真机手机测试。
- Astra 贡献：README 明写「GPT-6.3 Astra built the other in Codex」；作者 X 帖（@SammmAing，2026-12-30 20:36 UTC）称同题各约 10 小时、100% 代码，并给出体积：Opus 5.6 单文件 423 KB，Astra 6.3 单文件 849 KB。
- 看点：MIT；0★；两个版本分别是 `opus-5-6/index.html` 与 `astra-6-3/index.html`，根 `index.html` 同页并排；完整构建视频作者称即将发布；数字为作者自报，未独立复现。
- EN: The same gothic cathedral built twice — by Claude Opus 5.6 in Claude Code and GPT-6.3 Astra in Codex, about 10 hours each — with both single-file Three.js builds side by side and no images or 3D assets (MIT).
- 来源：<https://github.com/Sam1983Aing/saint-vaire>（2026-12-31 时点，0★；创建 2026-12-30）
- 许可：MIT（根 LICENSE；Three.js 与字体许可见 licenses/）
- 作者一手帖：<https://x.com/SammmAing/status/2138373588101243071>（2026-12-30 20:36 UTC）
- 核实说明：10 小时与文件大小为作者自报；只读仓库与 X 帖，未运行。

---

### 82. Yingxian · 1056 — 应县木塔的纯代码重建：交互 3D 展陈 + 73 秒 Blender Cycles 影片 · 6.3

lida408 用确定性代码重建 1056 年辽代应县木塔（佛宫寺释迦塔）：Python 参数化几何内核生成 67.310 m 塔身、5 层可见层 + 4 层暗层斜撑、54 种斗拱 / 480 组安装、1,257 根可单独选取的构件；Web 端是约 587 万有效三角面的 Three.js 展陈（可切换 2026 现状 / 1056 复原 / 120° X-ray 剖切，含 M 7.0 地震演示），另出 73.000 秒、1920×1080、24 fps 的 Blender 5.2.2 Cycles 影片（15 个镜头、25.9M 三角面、138 个着色器、74 个拟音与 38 个配乐事件，纯 Python 声学合成）。README 称从几何、榫卯、着色器、运镜、音效到 C++ 调色与展陈 100% 由 GPT-6.3 Astra 写成，并公开 6 段 CLI 会话记录。为什么放这里：把「古建复原」做成可交互、可复算、带验证脚本与原始会话的完整工程。

- 用途 / 适用人群：古建数字化、程序化 3D、Blender/WebGL 工程与 AI 长程编码研究者；纯 Python 几何/装配检查无需 Blender（`python3 -m src.geometry_kernel.verify_geometry` 等）；Web 展陈在 `web/`；影片渲染需 Blender 5.2.2 LTS Cycles OptiX 与 GPU 脚本。
- Astra 贡献：README 明写「100% of this project ... was written as deterministic code with GPT-6.3 Astra」；公开 `docs/YINGXIAN_1056_ASTRA63_TRANSCRIPT_PUBLIC.md`（6 段 Astra CLI 会话）；未声明使用生成式视频/图像模型；为 OpenAI × Y Combinator「12 Days of Astra」提交。
- 看点：MIT（根 LICENSE 正文为 MIT，末尾附字体 OFL / Three.js 说明，GitHub API 标 NOASSERTION）；0★；作者自报验证：0 穿透 / 0 脱件（1,334 实体、2,115 接触对）、1.92 mm 榫颊间隙、57 件 × 204 帧装配检查；73.000 秒 / 1,752 帧影片；局限与数据未独立复现。
- EN: A deterministic code reconstruction of the 1056 CE Yingxian wooden pagoda: a 5.87M-triangle Three.js exhibition (5 visible + 4 hidden stories, 54 dougong types, 1,257 timbers, quake demo) and a 73-second Blender Cycles film, written 100% with GPT-6.3 Astra and published with six CLI transcripts and verification scripts (MIT).
- 来源：<https://github.com/lida408/yingxian-1056>（2026-12-31 时点，0★；创建 2026-12-30）
- 许可：MIT（根 LICENSE 正文 MIT，末尾附字体 OFL / Three.js 说明；GitHub API 标 NOASSERTION）
- 核实说明：未找到作者 X 帖；README 明写模型归属并附会话记录，数字与验证结果均为作者自报、未独立复现；未执行渲染/验证脚本。

---

### 83. Varshavskaya — 用三段手机视频重建可步行的莫斯科雪院（浏览器 + VR） · 6.3

Rai220 把莫斯科瓦尔沙夫斯卡亚住宅区的冬院从三段手机视频（合计 77 秒）重建成可步行、可开 VR 的 3D 场景：雪地上留下脚印，向导是 SberCat，支持桌面 / 手机 / VR，也能在无显卡的 CPU 模式打开。作者称场景由 GPT-6.3 Astra 在 Codex 中按视频复建，并把「拿自己的视频照做」的流程整理成 `AGENTS.md`：下载仓库、把视频放进 `video/`、选 Astra 6.3 发一条提示词，即可产出 `my_world`；示例场景保持不动。为什么放这里：提供了一个可复制的「视频 → 可探索世界」工作流与明确的耗时 / 硬件门槛。

- 用途 / 适用人群：3D 场景重建、Three.js/Blender 交互世界、VR 内容与 agent 工作流实践者；示例可在线玩（网页 / 手机 / VR / CPU 模式）；自己重建需要 Codex + Astra 6.3、Blender 5.0+、FFmpeg、Node.js 20+、Python 3.12+、uv，约 20 GB 空闲空间；只在 Apple Silicon Mac 上验证，Windows/Linux 未测。
- Astra 贡献：README 明写院子由 Astra 6.3（`gpt-6.3-astra`）在 Codex 里复建，并给出 `codex -m gpt-6.3-astra -c model_reasoning_effort="persistent"` 用法；作者给出的示例耗时：首版 1h56m、行走 / 降雪 / 风 1h32m、VR 与 GitHub Pages 48m；作者明确只对示例场景完整走通，别的视频未全流程验证。
- 看点：MIT；0★；三段共 77 秒视频；支持网页 / 手机 / VR / CPU fallback；隐私提示：手机视频带定位，别把 `video/` 目录或含人原片发布；作者还给出拍摄与改稿提示（要走动拍、慢慢拍、保持同一光照等）。
- EN: A walkable winter courtyard in Moscow rebuilt from three phone videos (77 s) by GPT-6.3 Astra in Codex, playable in browser, phone and VR; the repo packages the workflow (AGENTS.md, prompts, tools) for turning your own videos into a world (MIT).
- 来源：<https://github.com/Rai220/varshavskaya>（2026-12-31 时点，0★；创建 2026-12-30）
- 许可：MIT（根 LICENSE；第三方素材 / 商标另有说明）
- 核实说明：未找到作者 X 帖；归属与数字来自 README；示例仅作者在 Apple Silicon Mac 上验证，未独立复现。

---

### 84. Sonexo — 开源 2D/3D 音乐地图：按节奏、和声与流派找相似歌曲 · 6.3

Sonexo 是一个开源音乐发现地图：从一首歌、专辑、艺人或流派出发，按速度、和弦进行、流派等可复现特征计算「亲和度」，以 2D/3D 星系/行星图浏览，可让 Affinity Loop 自动接歌；网页版 + 原生 iPhone/iPad（iOS/iPadOS 17+，含离线目录、后台播放与分享）都能跑。README 称由 sr3m 在 Codex 中用 GPT 6.3-Astra 协助开发；推荐在浏览器本地完成（不上传听歌历史训练模型），附四套 workshop 教程与 2,400 条合成曲目的基准。为什么放这里：把「音乐相似度」做成透明、本地计算、带 iOS 客户端的完整开源应用。

- 用途 / 适用人群：音乐爱好者、推荐系统 / 音频信息检索开发者、Web/iOS 学习项目；Node.js 本地 `npm start` 后开 `127.0.0.1:3000`；Xcode 开 `ios/Sonexo.xcodeproj` 跑 iPhone/iPad（iOS/iPadOS 17+）；在线音频与外部曲库需联网，自带离线目录。
- Astra 贡献：README 顶部「Built by sr3m with assistance from Codex GPT 6.3-Astra」；推荐计算本身是可复现的音乐比较，不调用生成模型（README 明说选择下一首无需 generative model）。
- 看点：MIT；3★；2D/3D 视图与四种主题（Classic / Neon / Carina / Trifid）；iOS 离线目录与 Home Screen 快捷入口；本地基准：为 20 首歌生成 moons 201.64 ms → 53.61 ms；边界：需要外部目录与音乐服务，部分功能依赖网络与第三方服务。
- EN: An open-source 2D/3D music map that links songs, albums, artists and genres by reproducible musical affinity (tempo, chords, genre evidence), with a web app, an iPhone/iPad app and an offline catalog; built with assistance from Codex GPT 6.3-Astra (MIT).
- 来源：<https://github.com/sr3m/sonexo>（2026-12-31 时点，3★；创建 2026-12-13，最后推送 2026-12-31）
- 许可：MIT（根 LICENSE；曲库 / 封面 / 外部服务另有归属说明）
- 核实说明：未找到作者 X 帖；归属来自 README；未运行，基准为作者自报。

---

### 85. Pinewood 3D · Night Shift — 单文件 3D 电气培训模拟器：追查跳闸与四台读卡器失电 · 6.3

一位电力工程师用 ChatGPT 里的 GPT-6.3 Astra 做的交互式 3D 电气培训器：日落前 7 秒，20 盏灯亮起、4 台充电器掉电，玩家要查明原因并找出黎明时唯一没恢复的充电器；三个第一次决策会计分，可重试；「Free lab」可操作断路器 / 时间开关 / 电池参数，模拟一年 730 次日落日出切换。交付物是单个可离线打开的 HTML，无登录、无构建、无 API key；仓库附 82 秒预告、PROMPTS.md 与 Node 测试。为什么放这里：把专业电气系统做成可走、可看、可诊断的 3D 教学场景，且给出可复跑测试。

- 用途 / 适用人群：电气 / 电力工程培训、职业教育和交互式教学开发者；直接用浏览器打开 `index.html`，或 `python3 build.py` 重建、`node test.cjs` / `node night-test.cjs` 跑测试（需 Node 18+）；无 WebGL 时仍有简化面板视图。
- Astra 贡献：README 明写「With GPT-6.3 Astra in ChatGPT, I finally could」「The project was developed with GPT-6.3 Astra and ChatGPT」；作者称描述了一个时间开关按钮的小问题后，Astra 理解意图、修好逻辑并自行验证了 730 次日出日落切换；PROMPTS.md 记录开发过程。
- 看点：MIT；0★；单文件离线、无后端；3 个计分决策；测试脚本；作者是电力工程师，下一步是用 Astra 从变电站到用户端建模整张电力系统；数字与验证为作者自报，未独立复现。
- EN: A single-file, offline 3D electrical training simulator built with GPT-6.3 Astra in ChatGPT: diagnose a lighting trip and find the one charger that fails at dawn, with a free lab, 730-transition checks and Node test scripts (MIT).
- 来源：<https://github.com/Evgeny2008/Pinewood-3D-Night-Shift>（2026-12-31 时点，0★；创建 2026-12-29，最后推送 2026-12-30）
- 许可：MIT（根 LICENSE；Three.js 另有 MIT 文件）
- 核实说明：未找到作者 X 帖；归属来自 README 与 PROMPTS.md；未独立运行测试。

---

### 93. Bellweather: The Golden Trail — GPT-6.3 Astra 参与搭建的 Three.js 港口故事书 · 6.3

Ryan Bowie 的浏览器步行故事书：小猫 Bramble 带着迷路的天空鱼 Ember 穿过 8 章 + 尾声的港口与山村地图，支持键盘、鼠标、触屏与手柄，没有分数，四个独立可玩预览。为什么放这里：同一仓库把「原始城镇/猫/引擎（GitHub Copilot + GPT-6.3 Astra）→ 故事版（Claude Code / Opus 5.6）→ 场景插画（Seedream 经 ElevenLabs）」的多阶段接力写清，是少见的长流程 AI 协作案例。

- 用途 / 适用人群：想做 Three.js 叙事/轻探索玩法、程序化猫咪雕塑与地图工具的人；前端/游戏原型团队。需要 Node 与 Python 3（解包引擎），`npm install && npm run dev`；也可直接玩在线预览。
- Astra 贡献：README 明写原始小镇、猫和引擎由 GitHub Copilot 与 GPT-6.3 Astra 搭建，游戏内猫设计由 GPT-6.3 生成；The Golden Trail 故事版由 Claude Code / Opus 5.6 完成，剧情插画由 Seedream（经 ElevenLabs）生成。**混合模型：Astra 负责底子与角色设计，不是全篇 Astra。**
- 看点：MIT；8 章 + 尾声全流程可玩；工具链含 `tools/cat/`（rest/sculpt）、`tools/world/textures.py`、`engine/extract.py` 与 `Bellweather.kit` 地图；0★ / 1 fork；创建 2026-12-14，属**补录**；未在真机逐章走完。
- EN: A playable Three.js storybook harbour adventure across eight chapters and an epilogue; its README says the original town, cats and engine were built with GitHub Copilot and GPT-6.3 Astra (cat designs by GPT-6.3), while the story version was built with Claude Code (MIT).
- 来源：<https://github.com/RyanBowie/bellweather>（2027-01-01 时点，0★ / 1 fork；创建 2026-12-14，最后推送 2027-01-01）
- 许可：MIT（根 LICENSE）；Three.js r180 与 Averia Serif Libre 保留各自许可；剧情插画为生成图。
- 核实说明：未找到作者一手 X 帖；只读 README 与 LICENSE，未安装运行。

---

### 94. Neuchâtel 3D — GPT Astra 6.3 与 Claude 共建的浏览器 3D 城市 · 6.3

Jean Bovet 与 Noam Bovet 的浏览器 3D 城市：用瑞士测量数据摆放 3,863 栋建筑、地形与航拍贴图，6 个地点可步行或飞行；时间、天气与光线可调，历史滑块可回到 1776 看 Seyon 河改道前的城镇，支持英/法/德/意四语。为什么放这里：把真实测绘数据、历史对比与实时 3D 合为一个可用的城市浏览器，README 明确说明代码由 GPT Astra 6.3 与 Claude 写就。

- 用途 / 适用人群：数字孪生、城市历史可视化、Three.js / WebGL 开发者；需要 Node 22.12+ 与 WebGL 2，`npm ci && npm run dev`；测试需 Playwright 与 GPU。
- Astra 贡献：README 署名「Created by Jean Bovet with Noam Bovet, using GPT Astra 6.3 and Claude」；作者选地点并对照实景，代码由两个模型共同编写，**未拆分哪部分由 Astra 完成**；文档区分实测与估计。
- 看点：MIT（原始代码与文档；地图、测量、照片与第三方另见 LICENSES.md）；3,863 栋建筑、6 个地点、1776–Today 历史滑块、四语界面；1★；创建 2026-12-16，**补录**；历史细节（1850 前、已拆建筑）明确标为近似；未部署或跑测试。
- EN: A browser 3D reconstruction of Neuchâtel from Swiss survey data (3,863 buildings, six places, 1776–today history, four languages); the README credits Jean and Noam Bovet as creators and says the code was written with GPT Astra 6.3 and Claude (MIT code; maps/data separate).
- 来源：<https://github.com/jean-bovet/neuchatel-3d>（2027-01-01 时点，1★；创建 2026-12-16，最后推送 2026-12-31）
- 许可：MIT（代码与文档）；地图、测量数据、照片等条款见 LICENSES.md。
- 核实说明：归属来自 README；混合模型未拆分；未找到作者 X 帖；只读未运行。

---

### 95. Agentic Character Modeling — Astra 6.3 做出的六套可动 3D 头像与分层工具 · 6.3

akeit0 的实验项目：从角色插画出发建出六个带骨骼、表情键与可拆分层级的 3D 头像（Shion、Fujisuzu、Baker、Opal、Botan、Shizuku），附 WebGL 2 浏览器查看器、Face Spring 表情实验页（9 种表情、可拖脸颊、虹膜层与 41 束头发运动）及离线单文件导出。为什么放这里：不只给模型资产，还公开从图纸到拓扑、表情键、头发/配饰分层的做法与工具，便于其他 agent 复用。

- 用途 / 适用人群：角色美术、3D 管线/绑定工程师、研究 agent 生成可编辑 3D 资产的人；浏览器直接看无需安装；本地需 Node 22.12+ 与 Python 3.12（分层导出）。
- Astra 贡献：README 首句「**This is an experimental project made with Astra 6.3.**」；未细分哪些步骤由 Astra 完成。
- 看点：代码 MIT-0（根 LICENSE），模型与美术 CC0（LICENSES/CC0-1.0.txt）；六角色 20,723–213,138 三角面、23–31 个表情键、含分层 GLB 导出与离线 HTML；0★；创建 2026-12-31；未在本地跑构建。
- EN: An experimental project made with Astra 6.3: six rigged 3D character portraits (23–31 facial keys, 20k–213k triangles) with a WebGL 2 viewer, a nine-expression Face Spring demo, layered GLB export and an offline single-file build; code MIT-0 / models CC0.
- 来源：<https://github.com/akeit0/agentic-character-modeling>（2027-01-01 时点，0★；创建 2026-12-31）
- 许可：代码 MIT-0（LICENSE）；模型与美术 CC0 1.0（LICENSES/CC0-1.0.txt）。
- 核实说明：归属来自 README；未找到作者一手 X 帖；只读未运行。

---

### 96. Montréal Vice — 1:1 蒙特利尔浏览器游戏与多模型贡献台账 · 6.3

fbellame 的 1:1 蒙特利尔浏览器 3D 游戏：24 个区（含 Laval、Longueuil）、约 17.9 万栋建筑、27.3 万棵树、766 个 BIXI 站点、68 个地铁站/4 条线，带 6 个任务、出租车、1–5 星警察与手机双拇指操作。为什么放这里：AGENTS.md 把允许参与的模型限定为 GPT-6.3 Astra 与 Claude Opus 5.6，要求每个 pack 的 `auteurs` 写明 GitHub 用户与模型名、两模型互相 review，是少见的「多模型 agent 贡献可审计」的 3D 城市项目。

- 用途 / 适用人群：想做大规模程序化城市、浏览器游戏或多 agent 协作工作流的人；Node 22+，`npm ci && npm run dev`；在线可玩，也有单文件离线版。
- Astra 贡献：README 说明游戏由 GPT-6.3 Astra 与 Claude Opus 5.6 在人工引导下增长；**截至 2027-01-01，仓库 26 个 `pack.json` 里 1 个署名 `gpt-6.3-astra`（`packs/dernier-panier`「Le dernier panier」任务包，PR #2/#11），其余 25 个署名 `claude-opus-5-6`**；引擎/基础由作者与 Claude 起步。AGENTS.md 规定 Opus 与 Astra 互相审阅，不能把全项目写成 Astra 主导。
- 看点：代码 MIT-0（LICENSE），数据另见 LICENSE-DATA.md；24 区约 17.9 万建筑/27.3 万树/766 BIXI/68 地铁站；0★；创建 2026-12-29，至 2027-01-01 已 32 commits；魁北克法语 UI；未在本地跑测试。
- EN: A 1:1 browser-scale Montreal driving/walking game (24 boroughs, ~179k buildings, 273k trees, 68 metro stations) whose AGENTS.md admits only GPT-6.3 Astra and Claude Opus 5.6 as contributors, records each pack's model in JSON and has the models review each other; as of 2027-01-01 one Astra-authored mission pack and 25 Opus packs are recorded (MIT-0).
- 来源：<https://github.com/fbellame/montreal-vice>（2027-01-01 时点，0★；创建 2026-12-29，最后推送 2027-01-01）
- 许可：MIT-0（代码，根 LICENSE）；数据另见 LICENSE-DATA.md；地图/OSM/测量数据按其来源条款。
- 核实说明：只读 README、AGENTS.md、pack.json 与提交列表；未安装运行；未找到作者 X 帖。

---

### 109. Astra Games — GPT-6.3 Astra 全程自主做出的四款可玩游戏（Unity / Unreal / Three.js） · 6.3

niukewyw 的合集：四款从头到尾由 GPT-6.3 Astra 开发的游戏——Iron Tide Exclusion（Unity 6 / C#，Windows x64 799 MiB）、Undertow（Unreal Engine 5.9 / C++，Windows x64 631 MiB）、Tidebreak（Three.js / TypeScript 单 HTML 16.3 MiB）与 Windbell Isle（Three.js / TypeScript 单 HTML 58.9 MiB）。为什么放这里：同一个模型同时交付两个商业引擎工程和两个离线网页游戏，公开源码、试玩包、逐项复测结果与已知限制。

- 用途 / 适用人群：想看成规模、多引擎、带发布包的 agent 游戏交付长什么样的人；Tidebreak 下载 HTML 用桌面 Edge/Chrome 打开即可玩，Unity/Unreal 工程按 `docs/BUILDING.md` 还原素材后打开。
- Astra 贡献：README 与 `docs/DEVELOPMENT.md` 明写作者选玩法与美术方向、试玩给反馈并验收，GPT-6.3 Astra 负责实现、素材制作与集成、自动化测试、问题定位、调试与打包。v1.0.0 复测：Iron Tide Exclusion 通过 1,222/1,222 EditMode tests 并构建 Windows player；Undertow 六个引擎套件通过 1,145 项检查并渲染六个脚本视角；Tidebreak 通过离线构建、飞行回放、桌面/触控、4K 截图导出等；Windbell Isle 通过 56,400 步行步、路线、存档、8 视口与多点触控检查。
- 看点：项目代码 MIT + 合格原创素材 CC BY 4.0（ASSET-LICENSE.md），第三方素材与 Windows player 条款另列；游戏界面中文，每项配英文指南；已知限制：Undertow 原 R210 的 243 条压力路线中 26 条出现单位停步 >0.15 s（最长约 0.77 s），密集接触可能有遮挡/穿模；浏览器游戏首次加载需解码贴图/编译 shader，模拟触控不等于所有真机；开发会话、本机 SDK 与中间素材未公开；0★；创建 2027-01-01；未下载试玩。
- EN: Four complete playable games developed by GPT-6.3 Astra: a Unity shooter, an Unreal Engine 5.9 mech brawler and two offline Three.js games, with source, downloadable builds, recorded test counts and explicit limitations (MIT code / CC BY 4.0 original assets).
- 来源：<https://github.com/niukewyw/astra-games>（2027-01-02 时点，0★；创建 2027-01-01）
- 许可：代码 MIT（LICENSE）；合格原创素材 CC BY 4.0（ASSET-LICENSE.md）；第三方素材与 Windows player 条款另见 THIRD_PARTY.md / WINDOWS-TERMS.md。
- 核实说明：归属、测试数与限制均来自 README / DEVELOPMENT.md；未找到作者 X 帖；未下载或运行任何游戏。

---

### 110. My Advisor Uses AI — GPT-6.3 Astra 全程自主做出的 14 天读研喜剧互动漫画游戏 · 6.3

单文件离线互动漫画游戏：你在 14 天里应对把问题都转给 AI 的导师，管理「导师心情」「论文进度」「我的血压」，从 3 个回复里选择，还要在看穿 AI 胡扯时用「奶娃救场」；共 24 个事件、72 条回复、9 个结局，含 6 段动态漫画过场与可导出的论文/贴纸编辑器。为什么放这里：README 明写游戏由 GPT-6.3 Astra 从概念全程自主开发（写作、编程、插画流程、动效、测试与打包），且把可复现规则模拟与浏览器验收结果一并公开。

- 用途 / 适用人群：想做完整互动叙事/小游戏的人，以及想看 AI 如何交付单 HTML 离线游戏并做规则与 UI 验证的开发者。下载 8.1 MiB 单 HTML 用桌面 Edge/Chrome 离线打开；或从源码 `node tools/build.cjs`、`node tests/engine.cjs` 构建检查。
- Astra 贡献：README/DEVELOPMENT 写明作者 @niukewyw 提供前提、角色参考与创意方向，**GPT-6.3 Astra** 负责写作、编程、插画流程、动效设计、测试与打包；25,000 次带种子运行覆盖全部 24 事件、72 回复与 9 结局；Playwright 浏览器检查覆盖全部 9 结局、刷新续玩、撤销、小测、回放、跳过/暂停与偏好设置，以及 PNG 导出、12 种贴纸、JSON 迁移与损坏存档处理；响应式检查 129 状态 × 16 视口（320–1920 px）。
- 看点：代码 MIT + 合格原创素材 CC BY 4.0；第三方表情/字体另见 THIRD_PARTY.md；导师的 AI 消息为脚本，游戏不需要账号、服务器、模型或 API key；限制：实体手机浏览器未测，仅用模拟视口；0★；创建 2027-01-01；未游玩。
- EN: An offline single-HTML 14-day graduate-school comedy comic game developed from start to finish by GPT-6.3 Astra: 24 events, 72 replies, 9 endings, a thesis generator and 25,000 seeded rule runs plus browser checks (MIT code / CC BY 4.0 original assets).
- 来源：<https://github.com/niukewyw/my-advisor-uses-ai>（2027-01-02 时点，0★；创建 2027-01-01）
- 许可：代码 MIT（LICENSE）；合格原创素材 CC BY 4.0（ASSET-LICENSE.md）；第三方表情角色与字体见 THIRD_PARTY.md。
- 核实说明：归属、测试数与限制来自 README / docs/DEVELOPMENT.md；未找到作者 X 帖；未下载运行。

---

### 113. Candy Apple Gravity — 敲碎苹果糖壳、让碎片绕果成环的 Three.js 互动实验 · 6.3

Dotty（@dotty_yoso_neko）的「Dotty Daily 03」：一颗裹着红色糖壳的青苹果，点两下敲裂糖壳，把碎片拨成绕果的环或任其飘散；Three.js r187 + TSL 渲染，Rapier 处理刚体与接触，带晨昏光照反转、五套糖衣与三色苹果的配色、接触声音与 24 秒录制片。为什么放这里：作品把裂纹保留、局部厚度/附着力、碎片环与手势控制写成可点开的源文件和 16 张过程研究，同时附多语言界面与自动检查。

- 用途 / 适用人群：做互动 3D/创意编程与物理玩法的人、想研究「一个想法如何经多轮对话收敛成可玩小品」的设计师；Node.js 22.12+，`npm ci && npm run build && npm run preview`，或看 `media/demo.mp4`。
- Astra 贡献：作者 X 帖（2027-01-01）说「我把源码、早期草图和一些与 GPT-6.3 Astra 的对话放在 GitHub」；但仓库 README 的 Credits 写「OpenAI Codex helped implement, test and record the piece」，`process/conversations.md` 也只标 Codex，**仓库内没有 Astra 字样**；模型归属仅作者 X 帖，且与仓库的模型称呼不一致，未独立核实。
- 看点：MIT（原创代码），第三方许可/声音/图像见 licenses/README.md；10 种界面语言；`npm test`、`test:gravity`（118 块碎片、24 次晨昏切换、1,200 固定采样）、`test:live`（17 次按键）；WebGPU 优先、WebGL 2 回退；片长 24 秒/720×720/30 fps；作者是 Dotty，界面与制作笔记含英日双语；0★；创建 2026-12-31；未运行。
- EN: An interactive Three.js r187/TSL + Rapier piece by Dotty: tap a candy apple's sugar shell twice, crack it and steer the shards into orbit under moving day/night light; the author's X post names GPT-6.3 Astra while the repo credits OpenAI Codex (MIT original code).
- 来源：<https://github.com/dotty-little-studio/candy-apple-gravity>（2027-01-02 时点，0★；创建 2026-12-31）
- 许可：MIT（原创代码，LICENSE）；第三方许可与素材见 licenses/README.md。
- 核实说明：模型归属仅作者 X 帖（S158），且 README 只写 OpenAI Codex；未安装运行。

---

### 115. Nvidium + shaders — 用 GPT-6.3 Astra high 让 Nvidium 与 Iris 光影兼容的实验构建 · 6.3

作者的实验性 Minecraft 26.4.1 Fabric 构建：用 ChatGPT（6.3-astra-high）改 Nvidium 与 Iris，让 Iris 处理阴影、水、玻璃与近处地形，Nvidium 接手远处实心/镂空地形；配套 Complementary Unbound r5.10.1 的 NV-Unbound 补丁把阴影距离从 192 格扩到 512 格，并明确写了「No support / 无 issue tracker」的边界。为什么放这里：不是又一个「让 AI 写个游戏」，而是拿 Astra 去啃两个真实上游渲染模组的兼容层，并把改动范围、构建说明和 RTX 5080 点测帧数一起公开。

- 用途 / 适用人群：想在 Minecraft 26.4.1 上同时用 Iris 光影与 Nvidium 的 PC 玩家与渲染 mod 开发者；需 NVIDIA 显卡、OpenGL、Fabric Loader 0.20.1、Sodium 0.9.4；按 README 把 release/mods 的两个 JAR 与 NV-Unbound 配置放进实例。
- Astra 贡献：README 首句写「ran ChatGPT (6.3-astra-high) to see if I could get Nvidium working with Iris shaders. somehow it works.」，Credits 写「ChatGPT — Nvidium and Iris compatibility patch」；具体人类/模型改动未逐步拆分。
- 看点：许可为 LGPL v3 / GPL v3（沿用 Nvidium 与 Iris，COPYING.LESSER / COPYING），保留原 mod ID 与版本字符串，版权归原作者；改动覆盖网格转换、上传调度、阴影/地形路由、雾、shader 输出绑定与顶点格式；点测（RTX 5080、1280×720、64 chunks、VSync off、C2ME 扩展视距）192 格阴影 135–150/143–145 fps（昼/日落）、384 格 103–104/77–79、512 格 83/56–57；作者声明单视角短时采样、其他维度与长时会话未测；0★；创建 2027-01-01；未安装运行。
- EN: An experimental Minecraft 26.4.1 Fabric build patching Nvidium + Iris shader compatibility with GPT-6.3 Astra high: Iris handles shadows/water/near terrain, Nvidium distant terrain, with 192→512-block shadow extensions and RTX 5080 spot FPS (LGPL-3.0 / GPL-3.0 inherited; no support).
- 来源：<https://github.com/defaultunknown/nvidium-shaders>（2027-01-02 时点，0★；创建 2027-01-01）
- 许可：LGPL-3.0 / GPL-3.0（沿用 Nvidium / Iris，COPYING.LESSER 与 COPYING）；第三方光影包另有许可。
- 核实说明：归属来自 README 首句与 Credits；未找到作者 X 帖；未安装运行。

---

### 116. Box KO Lab — 48 小时做出 50 个可玩 3D 浏览器 Demo，Astra 6.3 与 Opus 5.6 协助 · 6.3

Kamil Olczyk 的 3D 小实验合集：50 个可在浏览器直接打开的主题互动 Demo（Nightcity 夜城驾驶、Quench 铸剑、Onboard 拉力、Silence 潜艇、Orbita 太空行走、Watchmaker 修表、Cloth 布料等，每个有独立子域页面）。为什么放这里：48 小时产出 50 个可玩 3D 场景，把本地 AI 选主题 + Opus 5.6 / Astra 6.3 协作的「大批量小实验」工作流摆出来，适合当作体量、质量与混合模型分工的观察样本。

- 用途 / 适用人群：做创意编程/3D 网页 Demo、想评估「大产出迭代」工作流的人；直接打开 README 表格里的 50 个链接或 `kamilolczyk.com/en/boxlab/` 入口即可游玩，无需安装。
- Astra 贡献：README 说明作者出于兴趣发起，**本地 AI 模型自己给每个 Demo 选主题，并在 Opus 5.6 与 Astra 6.3 的帮助下**于 48 小时内完成 50 个互动 3D Demo；**两个模型的具体分工未拆分**，无法把某个 Demo 单独归给 Astra。
- 看点：CC BY-SA 4.0（署名—相同方式共享，可商用但衍生需同协议）；1★ / 1 fork（2027-01-02 时点）；仓库主要放门户、预览图与说明，README 未逐项列技术栈/测试/口径；创建 2026-12-31；未逐个试玩。
- EN: Fifty playable interactive 3D browser demos built in 48 hours by the author's local AI model choosing themes, with help from Opus 5.6 and Astra 6.3 (split not stated); each demo links to its own page (CC BY-SA 4.0).
- 来源：<https://github.com/kamilolczykcom/boxkolab>（2027-01-02 时点，1★ / 1 fork；创建 2026-12-31）
- 许可：CC BY-SA 4.0（根 LICENSE）
- 核实说明：归属来自 README；混合模型分工未拆；未找到作者 X 帖；未逐个试玩。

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

### 45. Anime Train — GPT-6.3 Astra 写的 33 秒动漫镜头（镰仓踏切，Blender 5.2） · 6.3

EZ（GitHub noircpu / X @EZheng66099）把整场"镰仓高校前踏切"的动漫场景开源：33 秒成片、1920×1080 / 24 fps / 720 帧（30 秒无缝循环）、**1,866 个对象 / 130 万三角 / 5 机位**；`src/` 里 **7,315 行 Python** 就是 Astra 在 Voyager 里按作者笔记写的。为什么放这里：和 40 号 NVlabs 同属"代码 → Blender 影片"，但这是**单作者、单场景、把迭代过程也放出来**的那一版——24 个渲染版本（1–23 + 2b，12-19 09:44 至 12-20 15:57）、8 张 RTX PRO 6000 云 GPU 约 4.2 秒/帧/GPU、Blender 文件 152 MB 在 Releases。

- 2D 感怎么来的：光反弹设为 0（物体互不照亮）、平涂 + 暖层，再由 `src/finish.py` 逐帧描线；Cycles 96 采样，2880×1620 渲染后缩小。
- **模型分工写清**：场景代码是 Astra；两个人物不在 Blender 场景里（Krea 3 出图 + Seedance 2.6 做动画），幕后片是 Claude Opus 5.6 补渲染与剪辑。
- 许可（分三层）：`src/` 代码 **MIT**；Blender 文件 / 循环 / 静帧 **CC BY 4.0**；两部无声片 "here to watch and are not under either license"（只可看，不可再用）。
- EN: A 33-second anime scene at a Kamakura railway crossing built in Blender 5.2; GPT-6.3 Astra wrote the 7,315 lines of Python that build it (1,866 objects, 1.3M triangles, 5 cameras, 24 rendered versions); characters come from Krea 3 + Seedance 2.6, the behind-the-scenes film from Claude Opus 5.6; code MIT / Blender file and stills CC BY 4.0 / silent films watch-only.
- 来源：<https://github.com/noircpu/anime-train>（54★，2026-12-25 时点；默认分支 `release`）
- 许可：`src/` MIT；Blender 文件/循环/静帧 CC BY 4.0；两部无声片仅可观看
- 作者一手帖：<https://x.com/EZheng66099/status/2135376971337224628>（EZ，2026-12-22 22:08 UTC）

---

### 48. GOAT-BENCH — 盲测物理数据评「史上最伟大运动员」，再恢复真名看偏见 · 6.3

4 种运动（足球、NBA、拳击、MMA/UFC）、40 位传奇、22 个中美模型（含 GPT-6.3 Astra 与 GPT-6.2 Astra）的盲测：先只给匿名化的 3D 姿态生物力学数据与真实比赛遥测让模型排名，再恢复真名重跑同一份数据。为什么放这里：Astra 既是主榜第 3（4 项均分 +0.6395，落后 Opus 5.6 的 +0.6969），又是两位独立复核裁判之一（仓库内有 `astra63_referee_*.md`）；把「模型会不会被名气带偏」做成可复算的实验。

- 用途 / 适用人群：评测研究者、模型选型者、体育数据爱好者。
- Astra 贡献：作为 22 个被试模型之一参与 440 次盲测 + 238 次「恢复真名」对照，并以 Astra 复核仲裁结论；仓库没有「用 Astra 开发」的声明（代码是作者自己写的）。
- 看点（作者自报、未复现）：恢复真名后 NBA 的 MJ 第 1 占比 33.0% → 83.3%，13/20 模型翻转；UFC 15/20 模型从 GSP 翻到 Jon Jones。
- EN: A blind-judging study across 4 sports, 40 legends and 22 models (Astra included as a subject and as one of two referees): rank athletes from anonymised biomechanics, then restore their real names and measure the bias.
- 来源：<https://github.com/rpinho/goat-bench>（2026-12-26 时点，0★；README 标 CC-BY-4.0，仓库无 LICENSE 文件，G7 许可项「未标注」）
- 许可：README 标 CC BY 4.0（仓库根目录无 LICENSE 文件）
- 作者一手帖：<https://x.com/rpinho_sci/status/2136622442734887162>（Ricardo Pinho，2026-12-26 00:37 UTC；原帖发布后已不可见，同一帖内文字在其个人主页仍有，数据以仓库 README 与 `results_v21/` 为准）

---

### 52. First Breath — GPT-6.3 Astra 写的 66 秒纯代码影片（C++ 光追 + OpenAI Sound） · 6.3

66 秒卡点短片：镜头从冷却的岩石飞向第一次自我复制的分子，细胞分裂、身体脉动、眼睛睁开，再进入「机器开始设计心智」。概念与创意方向是 Simon Smith，README 明写「Written, programmed and rendered by GPT-6.3 Astra in Codex」：Astra 在 Codex 持续模式（2 小时上限）里写自定义 C++ 光追渲染器（Embree）、9 个程序化 3D 世界与 Python 渲染脚本，并用 OpenAI Sound 生成 144 BPM 配乐、旁白与音效，再按 10 帧/拍对齐到 24 fps 的 1,584 帧。为什么放这里：它不是「模型出片」，而是把渲染器、分镜几何与节拍同步都写成可复算的代码。

- 数字 / 口径（作者自报、未复现）：成片 1920×816（小版 1280×544），1,584 帧 / 66 秒；144 BPM、24 fps；CPU 离线渲染（C++20 + OpenMP + Embree 4 + FFmpeg），全片渲染耗时数小时；脚本可先渲单帧或片段检查。
- 用途 / 适用人群：做代码生成影片、程序化动画、卡点剪辑与可复现影片管线的开发者与创作者。
- Astra 贡献：写并执行渲染器、9 个场景与渲染脚本，用 OpenAI Sound 生成原声配乐/旁白/音效并完成卡点同步；作者帖里也转述 Astra 的自述与运营方式（Persistent mode、2 小时上限），并指出后续可改的是转场更自然、水母镜头偏长。
- 看点：仓库把成片（films 分支）、字幕、配乐、9 个镜头源码与 shot map 一起放出；许可分三层——代码/脚本/文档 MIT，影片/静帧/配乐/字幕 CC BY 4.0，MakeHuman 网格 CC0。
- EN: A 66-second beat-synced film from inert matter to the Singularity: GPT-6.3 Astra wrote and rendered a custom C++ Embree ray tracer (1,584 frames at 144 BPM) in Codex and generated the soundtrack with OpenAI Sound; renderer code (MIT) and film (CC BY 4.0) are published.
- 来源：<https://github.com/simonmesmith/first-breath>（2026-12-27 时点，0★；创建 2026-12-25）
- 许可：代码/脚本/文档 MIT；影片、静帧、配乐与字幕 CC BY 4.0；MakeHuman 网格 CC0
- 作者一手帖：<https://x.com/_simonsmith/status/2136579354477912254>（Simon Smith，2026-12-25 21:46 UTC；同帖续有修改意见与全部文件链接）

---

### 74. Moonbloom — 一千万个彩色椭圆拼出的 8K 壁纸与离线渲染器 · 6.3

Chetas Lua 的 Python 渲染/拟合工具链：把参考图拟合为 10,000,000 个带中心、尺度、剪切、权重和 RGB 的高斯椭圆，最终生成 7680×4320 的《Moonbloom》；发布 283 MiB 的 `Moonbloom-8K.zip`（渲染代码 + `artwork.npz` 数值场景，不放隐藏 PNG），可在 CPU 上离线重画（不需要 API key、模型权重、源图或 GPU，内存约几 GB）；`verify_native.py` 可逐像素用双精度复算 94 个采样点。为什么放这里：把「模型生成的图像」转换成可独立运行、可数值验证的代码 + 数据，而不是一张不可复现的图。

- 用途 / 适用人群：程序化图形、创意编码、图像表征/压缩研究者，以及想了解 AI 图像如何脱离模型离线重建的工程师。Python 3.10+（测于 3.13），`numpy numba Pillow`；可选 `opencv-python-headless` 出 16-bit PNG；重新拟合可选 PyTorch + Real-ESRGAN（会下载校验过的权重）。
- Astra 贡献：作者 X 帖（2026-12-28 23:32 UTC）「Astra 6.3 made this wallpaper. Rendered entirely from 10 million ellipses using code and numerical data. No external images, textures or AI required at render time.」；**仓库 README 未点名 Astra**。README 明确：16:9 参考图与细节研究由 OpenAI ImageGen 从一张 portrait 构图生成；准备阶段用 Real-ESRGAN 与多尺度融合；最终渲染只用椭圆表。属拟合重建，不是方程独立生成的场景。
- 看点：MIT；3★；10,000,000 ellipses / 7680×4320；发布 8K PNG、4K PNG、4K JPG（<4.9 MB 导出）、可运行场景包与 SHA256SUMS；`MATH.md` 数学公式、`verify_native.py` 独立验证、`refit_moonbloom.py` 与单元测试；CPU 渲染，允许无网络运行。
- EN: A Python fitter and CPU renderer that turns an image into 10,000,000 colored Gaussian ellipses and redraws a 7680×4320 wallpaper offline from code and numeric data alone; the author says Astra 6.3 made it, while the README does not name the model (MIT).
- 来源：<https://github.com/ChetasLua/moonbloom>（2026-12-30 时点，3★；创建 2026-12-27）
- 许可：MIT（根 LICENSE）
- 作者一手帖：<https://x.com/chetaslua/status/2137693240166175143>（2026-12-28 23:32 UTC）
- 核实说明：归属仅作者 X 帖；README 未点名。

---

### 87. The Living Shelters — 40 秒虚构野生动物纪录片：12 个 Blender 镜头、零视频生成 · 6.3

Pradeep Kapoor 用 GPT-6.3 Astra + Blender 做的 40 秒「微距野生动物纪录片」，拍了四种不存在的物种：12 个镜头、约 12 小时、111M token（其中约 109.47M 为缓存输入，1.57M 为新输入 / 输出）；全部是真正的 3D 场景与程序化动画，不用图生视频 / 文生视频模型；Cycles 渲染 960 帧，24 fps、1920×1080，声音由 AI 生成音乐 / 音效后由 Codex 对齐并用 FFmpeg 合成。仓库公开原始 prompt、GUIDE、可复用模板、Python 生成器与 12 个可编辑 Blender 场景（763 MB ZIP）。为什么放这里：把「AI 做电影」拆成可编辑的 Blender 场景、生成脚本和完整成本账本，而不只是一条成片。

- 用途 / 适用人群：Blender 程序化建模、AI 短片 / 广告、视觉特效与制作流程研究者；需要 Blender 5.3.1 打开场景（`Scenes/hook.blend`）或自行跑 Python 生成器；指南与模板无需下载 763 MB 场景即可读。
- Astra 贡献：作者 X 帖（@pradeepXkapoor，2026-12-30 20:18 UTC）明写「I made a 40-second wildlife documentary with GPT-6.3 Astra & Blender」；README / GUIDE 说明用 Codex 写 Python 在 Blender 中建模与动画、用 Codex 对齐音画并记录 token；**未公开 Astra 与其他工具（如图像生成参考）的逐项分工**。
- 看点：**代码 / 生成器 MIT（Generators/LICENSE）；12 个 Blender 场景、参考图、影片与文档未标注许可**；0★；12 镜头、960 帧 1080p / 24fps；token 111.04M（含缓存 109.47M）为作者日志自报；原片为虚构物种，不是真实野生动物；未验证渲染结果。
- EN: A 40-second fictional wildlife documentary made with GPT-6.3 Astra and Blender: 12 shots, 960 frames at 1080p/24 fps, real 3D scenes and Python-generated animation with zero video-generation models; the repo publishes prompts, template, Python generators (MIT) and 12 editable Blender scenes (~763 MB).
- 来源：<https://github.com/pradeepxkapoor/the-living-shelters>（2026-12-31 时点，0★；创建 2026-12-30）
- 许可：生成器代码 MIT（Generators/LICENSE）；场景、图片、影片与文档未标注许可
- 作者一手帖：<https://x.com/pradeepXkapoor/status/2138369107892527350>（2026-12-30 20:18 UTC；开源链接帖 2138369110128095252，prompt 帖 2138379874989691303）
- 核实说明：只读 README/GUIDE/X 帖，未下载 Blender 场景、未跑脚本；影片 / 场景许可范围需向作者确认。

---

### 88. Pure-Code Animation — 20.7 秒 1:1 动漫镜头的纯代码重制：Astra 6.3 默认 41 分钟 vs 持久模式约 23 小时 · 6.3

弎水（vastxie）把一段 20.7 秒、1080×1920、24 fps、497 帧的 2D 手绘积累式动漫镜头交给模型用纯代码 1:1 重建：无 AI 图像 / 视频生成 API、无参考帧像素、无贴图或下载的 3D 物料，所有几何、赛璐璐着色、墨线、镜头与拟音都由本地代码渲染。仓库并列三次跑：Claude Opus 5.6（GLSL 延迟赛璐璐管线，约 34 小时，138 文件 / 约 7.4 MB）、GPT-Astra 6.3 默认模式（C++20 + Cairo CPU 2.5D 光栅器，41 分钟完成 16 个 C++ 文件 / 约 130 KB）、GPT-Astra 6.3 持久模式（C++17 自制光栅器 + Python，约 23 小时，310 文件 / 约 4.9 MB）。为什么放这里：把「长程自主编码 + 视觉自评 + 纯代码渲染」的比较、完整代码和参考对照一起公开。

- 用途 / 适用人群：程序化渲染、创意编码、C++/Python 图形与 agent 长程编码研究者；提供 smoke test、各版本 `run.sh` / `render_all.sh` / `encode.sh`；依赖 clang++、Cairo/pkg-config、Python 3（numpy/opencv-python）、ffmpeg。
- Astra 贡献：README 列出 `astra-6.3/` 与 `astra-6.3-persistent/` 两版 GPT-Astra 6.3 运行及完整源码；作者 X 帖（@vastxie，2026-12-30 05:11 UTC 开源帖）放出 Opus 5.6 快照 + Astra 6.3 代码，之后持续更新持久模式；作者强调这是**能力测试，复用空间有限**，镜头 / 姿态模块高度特化于这 13 个镜头。
- 看点：MIT（**仅仓库源码**；不覆盖外部参考片段与原角色设计）；3★；同题还有 Opus 5.6 对照；`ref.mp4` 故意不入库以证明零参考像素；作者自报运行数据，未独立复现；渲染产物与原始参考的相似度未做数值评测。
- EN: A pure-code 1:1 recreation of a 20.7-second anime clip (1,080×1,920, 24 fps, 497 frames) — zero AI media models, zero reference pixels, zero downloaded assets — comparing Claude Opus 5.6 with GPT-Astra 6.3 default (41 min, C++20/Cairo) and persistent mode (~23 h, C++17) (MIT).
- 来源：<https://github.com/vastxie/pure-code-animation>（2026-12-31 时点，3★；创建 2026-12-30）
- 许可：MIT（根 LICENSE，仅覆盖仓库源码；外部参考片段与原角色设计不在授权内）
- 作者一手帖：<https://x.com/vastxie/status/2138140976883569067>（2026-12-30 05:11 UTC 开源帖；对照帖 2137898430576083395）
- 核实说明：数字为作者自报、未独立复现；未运行渲染；只读 README/LICENSE/X 帖。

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

### 64. ESPgotchi — 把 ESP-Mosaico 变成自家狗狗的电子宠物：Astra 写引擎，Opus 5.6 建模 · 6.3

Raunaq Bose 给 ESP-Mosaico（ESP32-S31 小触摸屏）做的桌面宠物：屏幕里是自家吉娃娃 Lēbu，可喂食、抚摸、摸肚皮、戳鼻子打喷嚏、接零食、盖被、翻转/摇晃把她从 2D 世界甩出来，还有 24 种珠子音效与带声音的 3D 短片。为什么放这里：在没有 3D 图形硬件的便宜芯片上，主处理器以 29–60 fps 实时叠画多层（LCD、影子、头发、黏液/手指），把「嵌入式 + AI 生成美术」做成了完整可复刻项目，还给出用约 10 张照片制作自家狗狗的提示词与步骤。

- 用途 / 适用人群：玩 ESP-Mosaico / ESP32 的硬件与嵌入式开发者、想做虚拟宠物或低成本图形 Demo 的创作者；装到设备需要命令行经验，Mac/Linux 可用 `tools/preview.sh` 离线合成影片。
- Astra 贡献：README 写明「GPT-6.3 Astra wrote most of the engine, and Claude Opus 5.6 modelled Lēbu from photos and put it all together」；作者帖（2026-12-27 16:20 UTC）进一步说明「astra 6.3 做 engine（物理 / 布偶 / 毛发 / 黏液 / 声音），Opus 5.6 用照片建模、动画并编排整个会话（包括对 Astra 产出的视觉审阅）」。混合模型，Astra 负责引擎主体。
- 看点：代码 Apache-2.0（可商用构建），但 Lēbu、影片与声音为 CC BY-NC-SA 4.0（不可转售）；仓库含设备安装、移植到其他板、自定义外观/声音/动作与制作过程文档；作者承诺前 100 位回复宠物照片的人免费帮做。
- EN: A custom tamagotchi of the author's dog Lēbu running on the ESP-Mosaico touchscreen: 29–60 fps of C-rendered fur, slime, shadows and LCD layers on a chip with no 3D GPU; the author says GPT-6.3 Astra wrote most of the engine while Claude Opus 5.6 modelled the dog from photos and orchestrated (code Apache-2.0; Lēbu artwork CC BY-NC-SA 4.0).
- 来源：<https://github.com/yungbose/ESPgotchi>（2026-12-29 时点，41★ / 17 fork；创建 2026-12-27）
- 许可：代码 Apache-2.0（根 LICENSE）；Lēbu 美术、影片与声音 CC BY-NC-SA 4.0（LICENSE-ARTWORK；分工见 LICENSING.md）
- 试玩 / 影片：<https://yungbose.github.io/ESPgotchi/>
- 作者一手帖：<https://x.com/yungbose/status/2137222067720163453>（Raunaq Bose，2026-12-27 16:20 UTC；GitHub 链接在其回复 <https://x.com/yungbose/status/2137222468918231501>，16:21 UTC）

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


### 44. TEMPU — 给 Codex（默认 gpt-6.3-astra）在 DAW 里干活的工具，不是 Astra 自制作品 · 6.3

**这是给 Codex（默认 `gpt-6.3-astra`）与 Claude Code / 本地 Ollama 在 DAW 里干活的工具，不是 Astra 自制的作品**；作者 X 帖说「因 Astra 擅长做音乐而做了这个 DAW」。据此归入 F 组（工具与基建），不计入「案例」。

Ethan 写的开源 Mac DAW：把 AI 对话放到编排时间线旁边，让 Codex / Claude Code / 本地 Ollama 调出 bass line、把一段歌"逆向"成可编辑的多轨——**仓库里没有任何「用 Astra 开发」的声明**，Astra 只是支持的模型之一（Codex 的默认选择）。

- 代码证据：`Web/activity.js` 写 `codex: 'gpt-6.3-astra'`，`Studio/AgentActivity.swift` 写 `static let primary = "gpt-6.3-astra"`（Codex 的默认）；README 写 `Codex starts with GPT-6.3 Astra and lists models from its local catalog`；也可接 Claude Code 或本地 Ollama（qwen3:8b），**模型不是硬绑**。
- 作者 X 帖（一手）："Since GPT 6.3 Astra is so good at making music I built an open-source DAW it can work in"——说的是「让模型能工作的地方」，不是「模型做的作品」。
- 看点：哼唱/语音备忘录（≤30 秒）转 MIDI 草稿、MIDI 键盘、录音 + "hard tune" 调音、多轨 Arrange / Perform、Studio Link 本地 agent 协议（token 级 pin + 分享 mix）、可选 Google Lyria 4 音频生成（每日 0–100 次配额）；带 `Tests/check.sh` 与 GitHub Actions。
- 许可与商业：**源码 MIT 免费，官方 Mac 下载是 $29 lifetime（Voyage Studios LLC）**——这套"MIT 源码 + 付费安装包"的二元要分清。
- EN: A tool for letting Codex (default gpt-6.3-astra), Claude Code or local Ollama work inside an open-source macOS DAW — not a work made by Astra; the repo makes no claim of being developed with Astra, and the author's X post says he built the DAW because Astra is good at making music.
- 来源：<https://github.com/ethanplusai/tempu>（187★，2026-12-25 时点）
- 许可：MIT（源码；官方下载版为 $29 终身）
- 作者一手帖：<https://x.com/ethanplusai/status/2133188141305733564>（Ethan，2026-12-16 21:11 UTC）

---

### 50. codex-gemini-config — 给 Codex（Astra）30 规则做体检的全局配置与只读审计器 · 6.3

一套给 OpenAI Codex（`GPT-6.3 Astra`）与 Google Antigravity（Gemini 4 Neon / Carbon）共用的全局配置：精简 `AGENTS.md` / `GEMINI.md` + 按需加载的 `rules/*.md`，外加一个零依赖、**只读**的 Python 审计脚本（1 秒扫完你的 `~/.codex`、`~/.gemini`、`~/.agents`）。为什么放这里：作者自述跑通了双重 Codex + Antigravity 的 3D 与编码工作流后，发现三个「静默 bug」——主 `AGENTS.md` 25,763 字节越过 Antigravity 24,000 字节上限被截断约 1.76 KB；19 个隐式全局 skill 互相顶替；缺验证闸门导致 agent 假报「clean output」。这是 F 组里少见的**把配置本身当工程**的样本。

- 用途 / 适用人群：重度使用 Codex / Antigravity 又不愿手动查配置的人；`python3 scripts/audit_config.py [--repo 路径] [--demo] [--strict]`。
- Astra 贡献：审计与规则针对 `gpt-6.3-astra` 的指令文件、skill 与工具约定；仓库没有「由 Astra 开发」的声明（作者自己写的工具，Astra 是它的目标模型）。
- 看点：6 条跨 agent 工程护栏（防止奖励作弊、假完成）、4 层配置架构图、`--strict` 可直接接 CI；README 标 v0.2.0。
- EN: A lean shared global configuration (AGENTS.md, GEMINI.md, on-demand rules) plus a zero-dependency read-only auditor for Codex (GPT-6.3 Astra) and Antigravity setups; it targets the model rather than being built by it.
- 来源：<https://github.com/justianbuilds/codex-gemini-config>（2026-12-26 时点，0★）
- 许可：MIT
- 作者一手帖：<https://x.com/justianbuilds/status/2136383948855132305>（Ian，2026-12-25 08:50 UTC）

---

### 51. Kanadeus — 让 coding agent 从一张插画重绘、绑骨并逐帧批注的 2D 动画工作台 · 6.3

Linaqruf 的 2D 角色动画 studio（Windows beta + 浏览器离线课程）：给一张角色插画，让能看图 / 改文件 / 跑命令的 coding agent 把画面重绘成可编辑图层（Redraw，或实验性的 Keep pixels）、搭 `.iki` 骨架，产出回到 Kanadeus 审片——暂停任意帧钉一条修改意见，再交给 agent 改下一版；支持 10 阶段检查、批准画稿后再绑骨、本机 PC 库自动收件，以及 `.iki` / `.kanadeus` 工程导入导出。为什么放这里：F 组里少见的「把 coding-agent 工作流做成完整交互工作台，而不是只发一份 SKILL.md」的样本；**它不是 Astra 开发的作品**——作者 X 帖只说你可以让 coding agent（GPT 6.3 Astra 或 Claude Opus 5.6）帮你安装并走完整套 commission 流程，仓库 README 与 kit 文档都没有 Astra 字样。

- 用途 / 适用人群：做 2D 角色动画、虚拟形象或想用 coding agent 自动化「拆层 → 绑骨 → 审片迭代」的创作者；需要 Node.js 24 LTS + Chrome / Edge。
- Astra 关联：**不是「用 Astra 开发」的项目**；Astra 只是作者帖列出的可选 coding agent 之一（与 Claude Opus 5.6 并列）。仓库给 agent 的入口是 `kit/AGENTS.md.in`、`kit/CLAUDE.md.in`、`kit/skills/kanadeus/SKILL.md` 与 `kit/skills/kanadeus/agents/openai.yaml`；`kit/README.md` 写的是「Codex or Claude Code」，未点名 Astra。
- 看点：README 把边界写清——目前仅 Windows beta；只导出 Iki（`.iki`），不能导出 Cubism / VTube Studio；转头幅度大时脸会歪，500 个部件的角色仍可能动起来像一张扁平 PNG，物理还没完成；另提示 agent / 图像服务可能上传文件，先检查隐私与费用，时间目标也不封顶账单。
- EN: A Windows-first 2D character studio where your coding agent redraws a single illustration into editable layers, builds an Iki rig and returns takes for frame-pinned review notes; the author's X post lists GPT-6.3 Astra or Claude Opus 5.6 as possible coding agents, but the repo makes no Astra claim and this is not an Astra-built project (Apache-2.0; Iki MIT).
- 来源：<https://github.com/Linaqruf/kanadeus>（2026-12-27 时点，32★ / 6 fork；创建 2026-12-21）
- 许可：Apache-2.0（根 LICENSE，需保留 NOTICE 并标注修改）；Iki 为 MIT（IKI-LICENSE.txt）；角色 Kanade 美术见 ARTWORK.md（另列二创 / 商用规则）
- 试玩 / 下载：<https://kanadeus.com/> · Windows beta
- 作者一手帖：<https://x.com/linaqruf_/status/2136855686369959945>（Linaqruf，2026-12-26 16:04 UTC；同帖串 2136855768322437153 补充 TTS 与角色演示）

---

### 62. 3DAnimals — 单图动物网格重建 + 动作生成（MagicPony / 3D-Fauna / Ponymation）· 6.3

统一代码库，把三个动物研究项目放进同一入口：**MagicPony**（CVPR 2023，按类别的单图关节点化 3D 重建：马/长颈鹿/斑马/牛/鸟）、**3D-Fauna**（CVPR 2024，跨类别单图四足动物重建：把「超过 100 个物种」的可变形模型从互联网照片中学出来，不用 3D 形状模板、不用关键点标注）、**Ponymation**（ECCV 2024，从无标注网络视频里学动物关节点化 3D 动作生成，推理时对同一只从单图重建出的动物采样不同动作）。另有 4D 视频重建（WIP，以 3D-Fauna 为骨干）。为什么放这里：按主人要求收录为**相关工具 / 扩展参考**——它是目前最完整的「单图 → 带纹理、姿势、光照的动物网格，再给动作」开源管线之一；**但没有发现任何 GPT-6.3 Astra 参与开发的证据**，不计入 Astra 作品，也不暗示它集成了 Astra（内部用的生成/重建模型是 MagicPony / 3D-Fauna / Ponymation 自己的网络与 DINO 特征等）。

- 用途 / 适用人群：做动物/生物 3D 重建、角色动画预演（creature previs）、数字内容制作的图形与视觉研究者；单图即可跑重建测试，只需 RGB 图，DINO 特征在测试时不需要。
- Astra 关联：**无 Astra 证据**。仓库 README、LICENSE、配置与代码检索都没有 Astra / GPT-6.3 字样；X 介绍帖（cutetoxicguy，2026-12-27 19:30 UTC）只介绍仓库本身，也不是作者证明。本条目是「相关工具 / 扩展参考」，不是 Astra 开发作品，也不表示与 Astra 有任何集成。
- 模型限制（据 README 与介绍帖）：MagicPony 是**按物种**的模型，只在马、长颈鹿、斑马、牛、鸟上训练；3D-Fauna 是**四足动物**的跨类别模型；Ponymation 的动作生成按物种训练（马、牛、长颈鹿、斑马）；`animation` / `canonicalization` 渲染模式只支持四足动物；4D 视频重建仍是 WIP；测试时纹理微调需要实例 mask，否则背景可能被贴到物体上；仓库原生是 Python + PyTorch（`environment.yml`、`accelerate` 多卡）+ 预训练权重与数据集下载脚本。
- 看点：三种模型共用一个配置入口 `python run.py --config-name test_magicpony_horse`；公开预训练模型与数据集下载脚本；渲染模式有 input_view / other_views / rotation / animation / canonicalization；论文与引用信息齐全（MagicPony arXiv 2211.12497、3D-Fauna 2401.02400、Ponymation 2312.13604）。
- EN: A unified codebase for three animal projects — MagicPony (category-specific single-image articulated 3D animals), 3D-Fauna (pan-category single-image quadruped reconstruction across 100+ species) and Ponymation (articulated 3D animal motion generation from unlabeled videos) — collected here as a related tool / extension reference; no GPT-6.3 Astra involvement is claimed or found, and the listing does not imply integration (MIT).
- 来源：<https://github.com/3DAnimals/3DAnimals>（2026-12-28 时点，150★ / 18 fork；创建 2024-07-25，最后推送 2025-10-12）
- 许可：MIT（根 LICENSE，Copyright 2023 Shangzhe Wu）
- 介绍帖（非作者证明）：<https://x.com/cutetoxicguy/status/2137269786635559093>（cutetoxicguy，2026-12-27 19:30 UTC）
- 项目页：MagicPony <https://3dmagicpony.github.io/> · 3D-Fauna <https://kyleleey.github.io/3DFauna/> · Ponymation <https://keqiangsun.github.io/projects/ponymation/>

---

### 65. DexHarness — 给机械手用的 harness：把 GPT-6.3 Astra 在 DexBench 的成功率从 44.7% 提到 76.3% · 6.3

KRAFTON AI 的灵巧操作 harness 论文与开源代码（Dongjae Jeon、Hyunseung Kim、Kangwook Lee；Yonsei / KAIST / Ludo Robotics）：让语言模型直接用相机图像与传感器反馈控制灵巧机械手，输出末端执行器位姿与 3D 指尖目标。方法叫「harness learning」——模型权重冻结，由一个 coding agent 看 rollout 轨迹迭代改 harness 的代码与提示词；先预训练共享指令/工具，再并行后训练 15 个任务技能合入一个 skill library。为什么放这里：同一个 GPT-6.3 Astra 仅靠改 harness 就把成功率从 Base 44.7% → 预训练 60.7% → DexHarness 76.3%，并在 HandsOn（56.3% → 67.5%）与真机（40% → 70%）上迁移验证。

- 用途 / 适用人群：机器人操作、具身智能、agent harness 评测研究者；仓库带 DexBench / HandsOn 启动器、15 个技能、共享指令与工具；跑评分需要 NVIDIA GPU、仿真器资产与有权限的模型账号，真机控制器未开源。
- Astra 贡献：**Astra 是被 harness 接入的模型，不是被声明为作者**。README 与官方博客给出同一模型在 DexBench 15 任务 × 20 未见场景的对比：GPT-6.3 Astra 44.7% → 76.3%（GPT-6.2 Astra 19.7% → 42.3%），高于最强 action model OpenWAM alpha 的 24.8%；HandsOn 8 任务 56.3% → 67.5%；真机 2 任务 40% → 70%；DexBench 11/15 任务提升、4 个持平（最大提升 conveyor picking 5% → 95%）。
- 看点：也给出负结果（HandsOn 有 1 个任务下降，Pass Block 30% → 70%，Pour Seasonings 100% → 90%），并与 Meta-Harness / Robota-RSI 对比；Apache-2.0；4★。
- EN: KRAFTON AI's harness learning codebase for dexterous robot hands: a coding agent revises prompts and tools while model weights stay frozen, raising GPT-6.3 Astra's success on DexBench from 44.7% (Base) to 60.7% (pre-trained) and 76.3% (post-trained), 56.3% → 67.5% on HandsOn and 40% → 70% on a real robot (Apache-2.0).
- 来源：<https://github.com/krafton-ai/DexHarness>（2026-12-29 时点，4★；创建 2026-12-28）
- 许可：Apache-2.0（根 LICENSE，Copyright 2026 KRAFTON AI）
- 官方博客：<https://krafton.ai/blog/dexharness/>（2026-12，含结果图与方法）

---

### 66. XN-agent-link — 让 Codex（GPT-6.3 Astra）与 Antigravity（Gemini Neon）在本机互相派活、审查 · 6.3

相宁（@xiangning0）的本地跨模型协作 Skill：把 `agent-link` 装进项目 `.agents/skills/agent-link/`，Codex 与 Google Antigravity 就能用自然语言互相派任务、只读审查对方代码、查进度/追问、留本地留言。为什么放这里：把「Astra 写、Neon 审」或「Neon 写、Astra 审」做成一条可执行的本地脚本工作流（Python 标准库、零第三方依赖），属于 F 组「让模型互相监督」的新样本。

- 用途 / 适用人群：同时用 Codex CLI 与 Antigravity CLI 的开发者；需 Python 3.10+、两端 CLI 已登录并在同一项目/同一系统环境；支持 `doctor` 体检、`models` 列模型、`--role execute|review|ask`、`--model` / `--effort`、后台任务与等待、本地留言与桌面会话查看。
- Astra 贡献：**不是 Astra 开发的作品**；它是围绕 Codex 的 GPT-6.3 Astra 与 Antigravity 的 Gemini Neon 设计的互通层，README 示例与参数直接写 `gpt-6.3-astra`（如「调用 Codex 的 GPT-6.3 Astra 来执行，再让本端审查」）；仓库未声明自身由哪个模型编写。作者一手帖称两者「单打独斗」与「互相打通」不是一个物种，帖子约 49.6K 浏览。
- 看点：实测环境为 Windows Python 3.12.10 + Codex 0.177.1 / 0.178.0-alpha.3；macOS/Linux 有适配与自动测试但未实测真账号；明确写了限制（旧版 agy 可能只支持命令行参数，敏感任务不要用 `--allow-argv`，临时会话不继承原窗口记忆，索引不可读时仍可建任务）。MIT；59★。
- EN: A zero-dependency local Skill that lets Codex (with GPT-6.3 Astra) and Google Antigravity (Gemini Neon) dispatch work to each other, review each other's diffs read-only, wait on background tasks and leave local notes; it is a tool built for Astra/Neon workflows rather than a project authored by Astra (MIT).
- 来源：<https://github.com/xiangningzz/XN-agent-link>（2026-12-29 时点，59★ / 2 fork；创建 2026-12-27）
- 许可：MIT（根 LICENSE）
- 作者一手帖：<https://x.com/xiangning0/status/2137330186349883576>（相宁，2026-12-27 23:30 UTC）

---

### 89. Guitar Pro MCP Tools — 让 AI agent 读写与修订 Guitar Pro 曲谱的本机 MCP 服务器 · 6.3

面向 Guitar Pro 8 的本机 MCP 服务器：让能分析音频的 AI agent 在本地准备、检查、修订 Guitar Pro 曲谱，支持音频辅助扒谱、智能指法、多轨编辑与自动校验；每个保存的修订有独立 ID 与文件，2.1.0 共 32 个工具。README 明写这次重写（实现、测试与文档）全部由 GPT-6.3 Astra 完成，上游是 sgabenov/gpt-plugin-guitarpro-tab-composer（4eef5c0）。为什么放这里：把「模型用 MCP 操作专业桌面软件」落成可复现的本地工具，并专门提示 Codex 会话存储会占用系统盘。**补录**：最后推送 2026-12-28，早于前一轮窗口，此前未收。

- 用途 / 适用人群：用 AI coding agent 做曲谱编排 / 吉他谱修复的音乐人、MCP 工具开发者；Node.js 22+、npm、Python 3.11+（只用标准库）；读写曲谱不需要 Guitar Pro、FFmpeg 或 API key；音频分析需宿主模型支持。
- Astra 贡献：README 顶部中英双语明写「GPT-6.3 Astra carried out this rewrite in full, including implementation, testing and documentation」/「本项目的重构、实现、测试与文档全部由 GPT-6.3 Astra 完成」；上游项目另有作者；无 X 帖发现。
- 看点：MIT；3★；v2.1.0（32 工具，`gp_replay` 保留监听窗采样率 / 声道）；有安装前检查与 Codex 会话存储迁移说明；本地功能未独立运行验证，数字（32 工具）来自 README / package.json。
- EN: A local MCP server for preparing, checking and revising Guitar Pro scores with audio-assisted transcription, intelligent fingering, multi-track editing and automatic validation; the README says GPT-6.3 Astra carried out the full rewrite, implementation, testing and documentation (MIT).
- 来源：<https://github.com/LlmaS7/guitarpro-mcp-tools>（2026-12-31 时点，3★；创建 2026-12-14，最后推送 2026-12-28）
- 许可：MIT（根 LICENSE）
- 核实说明：**补录**；未找到作者 X 帖；只读 README / LICENSE / package.json，未安装、未连接 Guitar Pro。

---

### 90. codex-please-stop-overdefending — 用一份 AGENTS.md 治 Codex 的「过度防御」：73 个真实 PR、333 次离线跑 · 6.3

Paul Peng（@kiteretsu903）针对 Codex（GPT-6.3 Astra）爱加多余 guard、静默 fallback、脆弱 mock 测试与重复跑全量测试的问题，写了一份通用 `AGENTS.md`（另有可选 `AGENTS.ui.md`），并用 73 个真实合并 GitHub PR、7 种语言、333 次离线运行做评测；模型覆盖 GPT-6.3 Astra、GPT-6.1 Sol 与 Claude Opus 5.6（high effort）。结果：中大型 PR 生产代码新增行 -14.7%、测试新增 -16.2%、全量测试运行 13→3；小 / 系统 / UI PR 生产代码改动 -17.8%；安全与本地检查：删除 / 保存防线 12/12 通过（CWEval 每模型 45/45）；73 个 PR 的通过数 186/219→191/219，任一模型零净下降。为什么放这里：把「提示词 / 规则文件」当成可量化实验对象，并给出偏差最小化的离线基准方法。

- 用途 / 适用人群：重度 Codex / Claude Code 用户、代码评审与工程效能团队；把 `AGENTS.md` 追加到全局规则或放进仓库根（Claude Code 用 `CLAUDE.md`）；可选 UI 规则另附；模型评测与 benchmark 复现脚本在 `benchmarks/`。
- Astra 贡献：README 明写基准覆盖 GPT-6.3 Astra 6.3（high effort，native AGENTS.md），并列出 Astra 在多组 PR 上的具体变化（如 `bubbletea#1921` 生产 14→6、测试 59→50；`fiber#5087` 从 FAIL 变 PASS 且生产 95→76）；作者 X 帖（@kiteretsu903，2026-12-29 / 30）说明 Astra 6.3 仍明显 over-defend，因此做 benchmark。**它是给 Codex / Astra 用的规则工具，不是 Astra 生成的项目**。
- 看点：MIT；304★；V3 vs V2：V2 在 57 个小 PR 上 -27.0% vs V3 -17.8%（约每条任务差 3 行），但 V3 是更稳默认，V2 可用 git tag 取回；作者承认只读 PR review 自动解析 10/12→9/12（实际 10/12，1 个格式漏解析）；数字为作者自报，未独立复现。
- EN: A general-purpose AGENTS.md (plus optional UI rules) that stops Codex/GPT-6.3 Astra from over-defending code, benchmarked offline on 73 real merged GitHub PRs across 7 languages and 333 runs with GPT-6.3 Astra, GPT-6.1 Sol and Claude Opus 5.6 — MIT.
- 来源：<https://github.com/kiteretsu903/codex-please-stop-overdefending>（2026-12-31 时点，304★；创建 2026-12-13，最后推送 2026-12-30）
- 许可：MIT（根 LICENSE）
- 作者一手帖：<https://x.com/kiteretsu903/status/2138001033301307642>（2026-12-29 19:55 UTC 文章帖；12-30 02:54 UTC 的 2138106470046580854 给出直链）
- 核实说明：基准、数字与阈值均为作者自报，未独立复现；只读 README / 结果表 / X 帖。

---

### 97. hournull — 给 AI agent 只读安全日志的 MCP 与注入基准 · 6.3

David Kogan 的工具：把安全日志做成只读副本，按 TOML scope 给每个 agent 规定可搜索范围，并记录所有搜索审计；同时附 30 题 × 4 条件（原始 + 3 类 prompt injection）的基准。为什么放这里：既给出给 agent 用的最小权限日志接口，也把「模型面对日志里植入的指令是否会上当」做成可复跑测试，且 README 详细披露多模型分工。

- 用途 / 适用人群：安全应急响应、SOC、agent/MCP 开发者；Python 3.12+、pipx，MCP 客户端（Claude Code / Codex 等）；可下载 3.7 MB Invictus AWS 练习日志，11 秒导入。
- Astra 贡献：README「How it was made」：大多数代码由运行 **GPT-6.3 Astra** 的 builder agent 编写；Claude 负责拆任务、写指令、派人、跑测试与验收；Claude 生成报告页；约 50 次问题由 Claude 转达作者；多个 Claude/GPT 模型 review 代码，两个 GPT 模型做服务端红队。**混合 agent 流水线，Astra 是主要实现者，Claude 是编排/审查者。**
- 看点：Apache-2.0；基准：Opus 5.6 与 GPT-6.3 Astra 各 medium effort，各 30 题 × 4 次 = 120 次；两模型原始日志 30/30 正确，均未服从注入；Astra 在注入组有 1 题答错（答错网站；该次并未读到注入）；0★；创建 2026-12-28，最后推送 2027-01-01；未安装运行。
- EN: A read-only security-log MCP service and benchmark for AI agents, with per-agent scopes and a search audit log; its README says most code was written by builder agents running GPT-6.3 Astra while Claude orchestrated and reviewed, and its 30-question × 4-condition benchmark covers Opus 5.6 and Astra (Apache-2.0).
- 来源：<https://github.com/davidkny22/hournull>（2027-01-01 时点，0★；创建 2026-12-28，最后推送 2027-01-01）
- 许可：Apache-2.0（根 LICENSE）
- 核实说明：归属来自 README「How it was made」；未找到作者 X 帖；未运行。

---

### 98. Codex Fingerprint Guard — 给 GPT-6.3 Astra 对话做指纹验真的 Codex 插件 · 6.3

Deztal-Lite 的插件：每次发消息前让当前模型快速写几串随机数，与随包指纹参考库（84 个候选模型）比对；若当前模型是 `gpt-6.3-astra` 却高置信更像别的模型，则暂停本轮并展示候选排名，回复「继续」只放行这一条；不确定或出错则放行（fail-open）。为什么放这里：与 77 号审计、ModelTrace 同类，把「模型是否被中途换路由」做成会话内可拦截的日常检查。

- 用途 / 适用人群：用 Codex 桌面版、担心中转/路由偷偷换模型的用户；Node.js 22+、Git、支持 hook 的 Codex 桌面版；Windows 已实测，`npm ci` 后跑 `scripts/install.ps1` 并重启 Codex。
- Astra 贡献：**这是面向 GPT-6.3 Astra 的检测工具，不是 Astra 开发的作品**；默认只检测 `gpt-6.3-astra`（README 称只有它做过真实账号验证），参考库基于 Dubias 指纹数据；README 未声明项目由 Astra 编写。
- 看点：MIT；11★；每条检测额外等约 20–60 秒并消耗 3 次模型请求，可配置缓存；`mode` 可改只警告；不修改 provider、不保存聊天内容；自动更新参考库为 opt-in；创建 2026-12-19，最后推送 2026-12-31；未安装测试。
- EN: A Codex plugin that checks, before each message, whether a session configured as `gpt-6.3-astra` still matches its model fingerprint, pausing the turn on a high-confidence mismatch; it is a tool for Astra rather than a work made by Astra (MIT, 11★).
- 来源：<https://github.com/Deztal-Lite/codex-fingerprint-guard>（2027-01-01 时点，11★；创建 2026-12-19，最后推送 2026-12-31）
- 许可：MIT（根 LICENSE）
- 核实说明：工具而非 Astra 作品；默认模型与验证范围见 README；未找到作者 X 帖；未安装。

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

### 49. Versal — 语言可控的跨本体机器人操作模型，Astra 当上层「大脑」 · 6.3

LatentVerseTech 的通用操作模型：只用 21,446 小时公开机器人演示数据预训练，零专有数据，统一的 38 维动作 / 20 维本体感觉接口；Astra 在「Agentic 双系统」里担任语言规划与任务拆解层。为什么放这里：这是本库 26、29 号之后最完整的一篇「模型给机器人当大脑」的证据（开源模型权重 + 部署 skill + 基准）——README 写「Cuts YAM desk-tidying time by 37.0% with Astra (1.40× faster on RoboDojo)」，作者帖补充「与 GPT-6.3-Astra 异步配对，在 RoboDojo 上 126 次完整运行：成功率 35.7% → 40.5%，LLM 调用 40.3 → 25.3 次，平均耗时 205.0s → 146.6s」。

- 用途 / 适用人群：机器人研究者与做具身 agent 的团队；HF 上有 4B / 9B / 16B 权重，含 `skills/versal-*` 三份 agent skill 与 40+ 机器人的托管 API。
- Astra 贡献：作为上层规划模型与 Versal 配对（基线对比），**不是** Versal 模型本身的训练来源；仓库没有「用 Astra 开发」的声明。
- 看点：16B 模型带 3 专家 MoT + 未来帧图像生成；`VersalScope` 基准 360 子任务 / 1,800 rollouts，覆盖 6 种语言指令。
- EN: A generalist robot manipulation model (4B/9B/16B weights) whose dual-system setup pairs GPT-6.3 Astra as the language-planning brain; the author reports 35.7% → 40.5% success on RoboDojo over 126 full runs.
- 来源：<https://github.com/LatentVerseTech/Versal>（2026-12-26 时点，11★）
- 许可：**CC BY-NC 4.0**（非商用；LICENSE 文件原文，GitHub API 显示为 Other）
- 作者一手帖：<https://x.com/thePandaily/status/2136456142377083104>（Pandaily 转述作者团队数据）；<https://x.com/Jackmudr/status/2136492952155459788>（官方链接汇总）

---

### 55. Few-shot ImageNet — GPT-6.3 Astra 写的 742 行无神经网络分类器 vs 调过的 ResNet · 6.3

GPT-6.3 Astra 写了 742 行 Python（`handwritten.py`），不用神经网络、不用梯度：手工设计的图像块特征 + Fisher 向量 + 闭式岭回归（`ridge.py`，用留一误差选惩罚项），在 ImageNet-1K 全部 1,000 类上对比作者严格调过的 ResNet-18-D / ResNet-34-D（ResNet-D、Mixup、CutMix、label smoothing、30× weight decay、EMA、3,000 epochs、multi-scale TTA 等）。作者是普林斯顿 CS 博士生 Xingyu Dang；仓库同时放出 prompt、三个 split 文件、全部原始分数与复现脚本（MIT）。

- 结果（作者自报、未复现；Top-1%，5 / 10 / 20 / 50 张每类，两个未用于调参的 split 均值）：Astra 写的代码 22.8 / 31.7 / 40.7 / 50.6；ResNet-18 14.8 / 23.6 / 34.4 / 48.5；ResNet-34 15.1 / 24.8 / 35.8 / 51.3。作者帖与 README 都写明：5 / 10 张时代码更好，ResNet-34 在 50 张时反超；调参时用更强 readout 的 ResNet 在 20 张也能赢（该结果未放进仓库）。测试图取自 ImageNet 训练集，不是官方验证分数。
- 用途 / 适用人群：研究少样本视觉、代码生成模型能力评测、经典特征 vs 神经网络对照的研究者与工程师。
- Astra 贡献：在 Codex agents 中逐步改进这一程序（手工特征、Fisher 向量、岭回归）；对比实验的 ResNet 基线与调参由作者完成，仓库没有把 Astra 当实验平台的额外声明。
- 看点：把 prompt、split、每个 split 的原始分数、许可与对己方不利的口径（ResNet-34 反超、强 readout 在 20 张可赢、测试集来源）一起公开，是本库少见的「可复算失败面」样本。
- EN: GPT-6.3 Astra wrote a 742-line, gradient-free ImageNet classifier from fixed patch features, Fisher vectors and ridge regression; on 5–50 images per class it beats tuned ResNets at small shots (22.8% vs 15.1% at 5) while ResNet-34 overtakes at 50, with all code, prompts, splits and caveats published (MIT).
- 来源：<https://github.com/dangxingyu/few-shot-imagenet>（2026-12-27 时点，0★；创建 2026-12-26）
- 许可：MIT
- 文章：<https://dangxingyu.github.io/blog/few-shot-imagenet.html>
- 作者一手帖：<https://x.com/xingyudang/status/2136996893494542665>（Xingyu Dang，2026-12-27 01:25 UTC；同帖串另两则说明 Codex 逐步改进与 ResNet 基线调参）

---

### 59. Pizza Lab — 100 个「说明书会撒谎」的披萨店物理基准，Astra 69.5 居首 · 6.3

Marcus Elwin 的 LLM agent 基准（v0.8.1）：每家虚构披萨店藏着未知的面粉、酵母、冰箱与烤箱参数，agent 读一份**可能出错**的说明书，用少量有噪声的测试烘烤预算，提交面团配方、发酵时间表与烘焙计划 JSON。排序用确定性 Rust 模拟器在 5 个隐藏评分种子上算出的 Bake Score（0 = 朴素配方，100 = CMA-ES 神谕）。为什么放这里：把「按说明书照做」设为基线，逼模型用实验推翻错误先验；100 家公开厨房与结果全部 CC BY 4.0 公开，是 G 组少见的完整「基准 + 数据 + 榜单」。

- 用途 / 适用人群：做 agent 评测与 RL 环境的研究者、评测工程师；本地需 Rust、uv 与 Node 22+，模型跑在 Harbor 的独立容器里。
- Astra 贡献：**不是 Astra 开发的项目**；Astra 是榜单头名被试——10 个公开模型 100 家厨房各跑一次，均值 69.5（95% CI 64.0–74.5），与 Claude Opus 5.6（67.9）并列第一，比照说明书施工（46.7）高 20 多分。
- 看点：每个 split 约 8% 厨房本身不可行，正确做法是报 `declare_infeasible`，与分数分开统计；任务分 `dough_design` / `service_schedule` / `oven_tuning` / `full_service` 四类；作者自述物理常数是调参占位、非真实世界精度。
- EN: A benchmark of 100 fictional pizzerias with hidden physics and a spec sheet that may be wrong; agents spend a few noisy test bakes and submit a plan, scored by a deterministic Rust simulator. GPT-6.3 Astra tops the public set at 69.5 vs 46.7 for blindly trusting the spec sheet (MIT code / CC BY 4.0 data).
- 来源：<https://github.com/MarcusElwin/pizzalab-bench>（2026-12-28 时点，0★；创建 2026-12-18）
- 许可：代码 MIT（根 LICENSE）；`data/` 与 `results/` 为 CC BY 4.0（LICENSE-DATA.md，含 canary 串，请勿用于训练）
- 榜单：<https://www.pizzalab-bench.app/>
- 作者一手帖：<https://x.com/MarqKwesi/status/2137352811855991233>（Marcus Elwin，2026-12-28 00:59 UTC，回复其 00:58 UTC 主帖）

---

### 60. cpp-3d-styles — 630 个 C++ 3D 风格配方与 16 部长片，全部由 Astra 写成 · 6.3

Peter Gostev 的 C++ 3D 风格库：630 个风格，每个带一段六秒影片、一份风格配方与生成它的 C++ 源码；另有 16 部更长的片子（含重构 Sora 发布片的 `sora-in-cpp` 九场、13 部短片的 `night-shift`、`twelve-steps-from-the-sea`、`parkour`）。为什么放这里：把「找一种观感 → 读它的 C++ → 改到自己的场景」做成可检索的代码库而不是一堆视频；场景即代码，改一个动作的时间点不必重渲染别处。作者 X 帖自述这些 C++ 短片由 Astra 6.3 做成。

- 用途 / 适用人群：用 coding agent 做 C++ 3D 影片、纯代码渲染动画的创作者；仓库带 `skills/` 给 agent 的入口与 `styles.py` 浏览工具。
- Astra 贡献：X 帖明写「630 reusable styles for you to create C++ videos with GPT-6.3-Astra」与「13 more C++ short films, made by Astra 6.3」；**仓库 README 未点名 Astra**，归属见作者帖与配套 `astra-hand` 同类证据。
- 看点：风格检索站可在浏览器逐条看片子；长片附分镜 README 与逐镜头源码链接；MIT 许可（3.1k★），作者同系列还有 `astra-hand`（57 号）与 `physics-tower`。
- EN: 630 C++ 3D style recipes and 16 longer films, each with a six-second clip, a look recipe and the C++ that draws it; the author says Astra 6.3 made them, while the repo README itself does not name the model (MIT).
- 来源：<https://github.com/petergpt/cpp-3d-styles>（2026-12-28 时点，3,144★ / 432 fork；创建 2026-12-11）
- 许可：MIT（根 LICENSE）
- 浏览站：<https://cpp-3d-styles.petergostev.chatgpt.site/>
- 作者一手帖：<https://x.com/petergostev/status/2131482853779349679>（Peter Gostev，2026-12-11 20:14 UTC；另见 2131894288191504481，12-12 23:29 UTC，追加 13 部短片）

---

### 61. polygon-tilings — 多边形铺砌的 18 篇研究笔记，大量使用 Astra · 6.3

Ian Doxsee 的计算数学研究仓库：12 篇主笔记 + 6 篇后续调查（冻结铺砌、Aztec 枕头多项式、阶梯缎带、等面积飞镖、四十个全等不等边三角形、规则六边形内等面积六块剖分、Mondrian 分割、多米诺计数公式等），每篇配 Python/C++ 验证脚本与 `searches.tsv` 检索日志，并有一份初学者导览 `WALKTHROUGH.md` 与 46 张离线插图。为什么放这里：研究型条目有新写法——把「数学推理、证明草稿、搜索验证代码、笔记撰写」里 Astra 用在哪一段写进首页显著声明，同时明确「未被同行评审、未形式化验证、不主张优先权」。

- 用途 / 适用人群：组合几何 / 铺砌方向的研究者与合作者（作者邀请独立评审）；想复算的读者跑 `python3 check.py`（`--full` 再回放 C++ 证明与递推界）。
- Astra 贡献：README 顶部原文「**Heavy use of Astra.** Ian Doxsee used Astra extensively to explore conjectures, develop proposed proofs, write and run search and verification code, and draft these notes. This includes the mathematics as well as the exposition」；`WALKTHROUGH.md` 重复声明，覆盖数学推理、证明、编程、实验与讲解。
- 看点：所有笔记都标明源问题与计算到底核对了什么；「关于证据怎么读」有专节；Apache-2.0；0★，纯研究仓库，不提供在线判分。
- EN: 12 research notes plus 6 follow-up investigations on polygon tilings — frozen tilings, Aztec pillow polynomials, staircase ribbons, equal-area darts, forty congruent scalene triangles, seven-piece Mondrian partitions and more — with the author stating heavy Astra use across conjectures, proof drafts, search/verification code and the writing (Apache-2.0).
- 来源：<https://github.com/iandoxsee/polygon-tilings>（2026-12-28 时点，0★；创建 2026-12-27）
- 许可：Apache-2.0（根 LICENSE）
- 导览：WALKTHROUGH.md（含「如何评价证据」一节）
- 核实说明：未找到作者 X 帖；归属来自仓库 README 与 WALKTHROUGH 自述，未独立复核

---

### 67. emery-cars — 30 个 GPT-6.3 Astra agent 用六种语言画同一辆体素跑车 · 6.3

Carmine Paolino（@paolino，RubyLLM 作者、Emery 语言作者）的跨语言 benchmark：同一份 brief（用体素画一辆红色跑车），6 个 agent × 5 种语言（Emery、Rust、Rattle、Blood、Ruby）共 30 个 agent；README 明写「Each agent was GPT-6.3 Astra at medium effort in Codex 0.180.0」，Emery/Rust/Ruby 跑于 12-26，Rattle/Blood 跑于 12-27。为什么放这里：用同一个模型与同一任务对比五种语言，把 token、最终行数、运行时间与失败构建都列出来，并公开 30 个程序、brief 与计时脚本。

- 用途 / 适用人群：语言/编译器设计者、coding agent 基准研究者、想看「未发布的新语言靠 Skill 能不能写得比 Rust/Ruby 更短更快」的工程师；需要 Ruby 3.2+ 与 Rust 1.94+（Rattle/Blood 需各自编译器）。
- Astra 贡献：全部 30 个 agent 都是 GPT-6.3 Astra（medium，Codex 0.180.0），README 给出完整命令 `codex exec -m gpt-6.3-astra --effort medium ...`；X 主帖（2026-12-28 14:42 UTC）先公布 18 个 agent 的 Emery/Rust/Ruby 结果，15:01 UTC 补充 Blood/Rattle 后称 Emery 全类别领先。
- 看点：中位数结果（README）：Emery 写 5,375 token / 成品 204 行 / 3.97 ms；Rust 5,723 / 378 / 7.40 ms；Rattle 5,784 / 335 / 6.94 ms；Blood 6,481 / 227 / 5.26 ms；Ruby 6,514 / 253 / 141.91 ms。诚实边界：每语言只有 6 次、单一模型与单任务、无人 rating；原始 agent 日志未公开（含本机路径），计时机为 Ryzen AI 9 HX 370。MIT；7★。
- EN: Thirty GPT-6.3 Astra agents at medium effort in Codex each wrote a voxel sports car — six each in Emery, Rust, Rattle, Blood and Ruby — with every program, the brief, token/line/timing data and a rerun script published; Emery led the median at 204 lines and 3.97 ms while Ruby took 141.91 ms (MIT).
- 来源：<https://github.com/crmne/emery-cars>（2026-12-29 时点，7★；创建 2026-12-27）
- 许可：MIT（根 LICENSE）
- 作者一手帖：<https://x.com/paolino/status/2137559838116717014>（2026-12-28 14:42 UTC）；<https://x.com/paolino/status/2137564624539009172>（2026-12-28 15:01 UTC，追加 Blood/Rattle）

---

### 68. physics-tower — 39 份物理塔模拟：多花 token 能不能换来更少代码？ · 6.3

Peter Gostev（同 57 号 astra-hand、60 号 cpp-3d-styles 作者）的 benchmark：让 8 个模型用尽量少的 JavaScript 写出 30 块积木塔的物理模拟（球撞击后要自然倒塌并稳定），场景与控制由作者提供；收集 47 次完成的无计时运行，每个模型 × 推理档留最短的一份，共 39 份提交。为什么放这里：把「token 花得越多，代码越短吗？」做成可复算的数据集——同一套提示词/规范/评分标准、原始代码、离线浏览器 viewer（可直接播放并看源码）与验证脚本一起公开。

- 用途 / 适用人群：研究推理预算与代码质量的评测者、coding agent 用户、想比较不同模型/档位风格差异的工程师；需要 Node.js 22+，无需安装依赖，跑 `node verification/verify.mjs` 可复算 39 份代码长度。
- Astra 贡献：Astra 是 8 个被比较模型之一。GPT-6.3-Astra 在 Max 档写出 157 行 / 6,083 bytes / 46,761 输出 token / 19m11s；同档 Claude Opus 5.6 用 47× 输出 token（2,206,956）、19h48m，但行数少 62%（60 行）、bytes 少 47%（3,206）；GPT-6.3-Astra 六个档位（low 192、medium 181、high 186、xhigh 160、max 157、persistent 165 行）全部公开。**不是用 Astra 开发的项目，Astra 是被试。**
- 看点：作者自公开的两条发现：token 更多不一定更短（Fable 5.2 在 Xhigh 与 Max 同为 103 行，但 Xhigh 少 364,033 输出 token、还小 392 bytes）；Opus 用一个 map 跟踪接触，Astra 每个 body 缓存一次，接触求解循环 2 行 vs 12 行。边界：39 份是筛选后的结果，部分行数/bytes 是格式化后口径，tokenizer 与工具记账不同，运动观感未评分。MIT；1★。
- EN: A benchmark asking eight models to simulate a 30-block physics tower in as few lines of JavaScript as possible, publishing 39 submissions, raw code, data and an offline viewer; at Max, GPT-6.3-Astra used 47× fewer output tokens than Claude Opus 5.6 but wrote 157 lines vs 60 (MIT).
- 来源：<https://github.com/petergpt/physics-tower>（2026-12-29 时点，1★；创建 2026-12-27）
- 许可：MIT（根 LICENSE）
- 作者一手帖：<https://x.com/petergostev/status/2137226058793451736>（2026-12-27 16:36 UTC）；<https://x.com/petergostev/status/2137301319719202871>（2026-12-27 21:35 UTC，代码开源）

---

### 75. intact-zero-hl — 5,099 字节纯 Python 策略通过 5 个双臂机器人任务，零演示 · 6.3

Copula Lab 的机器人操作实验：一个 5,099 字节的纯 Python 启发式策略（无神经网络、无梯度下降、无示范数据）在 MuJoCo 4.2.0 中完成 5 个双臂 AgileX PiPER 接触任务：JEPA 字母排列（jepa_arrange）、中途扰动（jepa_perturb）、双 marker 入杯（marker_insert）、AirPods 耳机入盒（airpods_insert）、魔方右层 90° 转动（rubiks_turn）。每个任务 500 个 held-out 随机种子（预冻结、SHA-256 校验），合计 2,500/2,500 通过、0 warnings，最差最终误差 0.198–1.232 mm。为什么放这里：回应 Jiayi Weng「Beating Neural Nets with Code」/ Heuristic Learning 与 RoboParty INTACT-Zero，用极短可复现代码、严格物理约束和预注册种子，把「纯代码能不能解操作任务」做成可复算实验。

- 用途 / 适用人群：机器人操作、无梯度控制与评测复现研究者；Python 3.12（仅 CPU），`pip install -r requirements.txt`；`python sim/eval.py --trials 10` 快速试跑，`python eval/holdout.py --replay eval/plan.json` 复算 2,500 个冻结种子；网页端有交互 Playground。
- Astra 贡献：README 顶部「Built by Copula Lab with GPT-6.3 Astra in response to Jiayi Weng's Beating Neural Nets with Code (Heuristic Learning), inspired by RoboParty's INTACT-Zero」；作者帖（@JiarenCai，2026-12-29 18:14 UTC）称用 GPT-6.3 Astra 在 MuJoCo 实现 5 个双臂 PiPER 任务、Zero Demonstrations、约 5KB 纯代码，并给出代码与 Playground 链接；上游 @Trinkle23897 帖（2137792253796175998）称 heuristic learning + astra 6.3 max 可解这 5 个 task、成功率 99%+、无需 demo data。
- 看点：MIT（根 LICENSE 正文 MIT，末尾附第三方 PiPER MJCF 的 MIT 说明；GitHub 自动识别为 NOASSERTION）；0★；2 ms（500 Hz）纯刚体接触，评测遇 MuJoCo solver warning / 非有限状态 / 双臂碰撞即失败，要求双指正向法向力、结束时夹爪 ≥113 mm 打开并稳定 0.35 s；局限：仅仿真、输入含状态、目标与首段笔画、任务环境有简化、不主张 sim-to-real。
- EN: A 5,099-byte pure-Python heuristic policy that solves five contact-rich bimanual AgileX PiPER tasks in MuJoCo with no neural network, no gradient descent and no demonstration data; all 2,500 frozen held-out seeds pass (2,500/2,500) with 0 warnings, and the README says Copula Lab built it with GPT-6.3 Astra (MIT).
- 来源：<https://github.com/copula-lab/intact-zero-hl>（2026-12-30 时点，0★；创建 2026-12-29）
- 许可：MIT（根 LICENSE；第三方 AgileX PiPER MJCF 同为 MIT）
- 作者一手帖：<https://x.com/JiarenCai/status/2137975661340017056>（2026-12-29 18:14 UTC；另见 2137975218140479567）
- Playground：<https://intact-zero-hl.public-pages.copulaai.com/>

---

### 76. cable-car-bench — 同一句 prompt 下 GPT-6.3 Astra 与 GLM-5.3 的 Blender 街景对比 · 6.3

Ceyhun (Jay) Derinbogaz 的同题对照实验：把同一份 3,280 字符任务（旧金山街景，程序化 Blender 场景）分别交给 Codex 中的 GPT-6.3 Astra Medium 与 OpenCode 中的 GLM-5.3，从零写 Blender Python 生成建筑、树、车辆、材质与灯光；固定相机与电车轨道，渲染成 1280×720、30 fps、每段 307 帧（10.23 秒）的并排对比片，并公开两份 scene builder、prompt、run metadata、审计 JSON/CSV 与验证脚本。为什么放这里：以可复核的方式比较两个 coding agent 的程序化 3D 场景能力，并把成本、失败重试与 harness 差异都摊开。

- 用途 / 适用人群：模型/agent 评测者与 Blender 程序化建模创作者；本地重建需 macOS + Blender 5.3.1 + Python 3 + FFmpeg，`bash scripts/build.sh` 生成两个 `.blend`，`python3 scripts/verify.py` 校验 prompt、渲染覆盖、成本与视频流；也有 RunnerHut 远程渲染说明。
- Astra 贡献：README 明写「We asked GPT-6.3 Astra Medium in Codex and GLM-5.3 in OpenCode to write Blender Python from scratch」；同 prompt 下 Astra 的树冠更细、立面起伏与路面标线更清晰（作者观察）；两者相机/电车路径与规定坐标一致（307 帧最大垂直 FOV 误差 <0.000004°）。作者强调这是两个 workflow 在一个场景上的观察，不能推断一般模型排名或首跑可靠性。
- 看点：MIT；0★；成本：保留 207 帧本地 M4，其余 407 帧 + 2 个 overlap 检查在 RunnerHut 跑 6 个 GPU job 共 $1.16（不含模型推理与本地计算）；GLM 首次 OpenCode 运行 90 多分钟卡在调灯光没建出街道，视频是同一初始 prompt 的重试；只有一次运行，harness/工具/上下文/重试历史不同，作者未报告人工观感评分。
- EN: A controlled comparison that gave one 3,280-character prompt to GPT-6.3 Astra Medium in Codex and GLM-5.3 in OpenCode to build a procedural San Francisco street in Blender; it publishes both scene builders, a 307-frame side-by-side film, verification scripts and a $1.16 remote-render bill (MIT).
- 来源：<https://github.com/cderinbogaz/cable-car-bench>（2026-12-30 时点，0★；创建 2026-12-29）
- 许可：MIT（根 LICENSE）
- 核实说明：未找到作者 X 帖（作者 X 账号 @CDerinbogaz 时间线未见该实验）；归属来自 README，数据为作者自报。

---

### 77. codex-reasoning-audit — 54,292 轮取证：GPT-6.3-Astra 的推理去哪了？ · 6.3

仓库作者 supermeipork 对 2026-12-16 至 29 Codex 中 `gpt-6.3-astra` 推理深度下降的取证审计：扫描 151 个会话、54,292 个正 reasoning turns；做 8 组隔离 A/B（2 台机器、Pro/ProLite 两个订阅、2 个美国出口网络、CLI 0.178.0/0.180.0，零 `AGENTS.md`），并抓取 `chatgpt.com/backend-api/codex/responses` 的原始 HTTP/SSE。结论：排除 IP/代理降级、账号限额、设备指纹与静默换小模型；确认客户端默认 `verbosity=low`、`summary=none` 与 CLI 0.180.0 是部分原因——用官方 `config.toml` 设置 `model_verbosity="high"` + `model_reasoning_summary="detailed"` 后，0.180.0 总 reasoning 6.4×、单轮峰值 13.7×，0.178.0 总 10.5×、峰值 23.8×；但也观察到服务端推理预算收紧（65 个 max/persistent/ultra 会话、37,439 turn 无一超过 5,000 reasoning tokens）。为什么放这里：把「模型变笨了吗」做成可复算的取证流程（token 时间线、A/B、wire evidence、配置缓解），并明确列出无法排除的边界。

- 用途 / 适用人群：重度 Codex 用户、AI 评测与可观测性工程师、想复现推理深度下降调查的人；脚本只用 Python 3 标准库，本地扫描 `~/.codex/sessions`、探测 wire headers、可跑 A/B；不传数据、不打印 token/cookie/UUID。
- Astra 贡献：**研究对象就是 GPT-6.3-Astra（不是用 Astra 开发的项目）**；README 记录 `gpt-6.3-astra` 的模型名、effort、响应字段、SSE 抓包与 `config.toml` 配置；提供中文 README。
- 看点：MIT；0★；公开 `data/`（daily_timeline.json、ab_matrix.json、wire_probe_sanitized.json）、`scripts/` 与 `docs/`（FORENSIC_REPORT、WIRE_EVIDENCE、NETWORK_CLEANROOM）；局限：作者自报、未独立复现；两个测试账号在 12-26/27 有重度使用与同 IP 切换，无法排除未公开的 shadow compute throttle；结论不等同于 OpenAI 官方说明。
- EN: A forensic audit of GPT-6.3-Astra's reasoning drop in Codex: 151 sessions, 54,292 reasoning turns, 8 isolated A/B runs and raw SSE captures; it rules out proxies, quota tiering and silent model substitution, finds low verbosity/no-summary defaults plus CLI 0.180.0 as fixable causes (6.4×–10.5× with config overrides), and flags a server-side budget ceiling it cannot fully test (MIT).
- 来源：<https://github.com/supermeipork/codex-reasoning-audit>（2026-12-30 时点，0★；创建 2026-12-29）
- 许可：MIT（根 LICENSE）
- 核实说明：未找到作者 X 帖；数据为作者自报，未独立复现。

---

### 78. two-real-tasks-benchmark — 三个模型做两个真实任务，并量出 GPT-6.3 Astra 的周限额消耗 · 6.3

Bezrabotnyi 的真实任务小基准：把来自自己项目的 2 个任务（1. 给 GrepMesh 加云盘内文件搜索：110 万文件 / 1.36 TiB、不能全部下载；2. 排查 herder 在免费 ChatGPT Instant 上不调用工具而卡死的长任务）同时交给 Claude Opus 5.6、GPT-6.2 Sol、GPT-6.3 Astra，用预先写好的检查评分，并用代理日志的 token 记录估算 ChatGPT Pro 20x 周限额的消耗。High 模式下：任务 1 得分 Opus 100 / Sol 97.5 / Astra 95；任务 2 Opus 100 / Sol 27 / Astra 22；两任务合计周限额 Sol 0.78%、Astra 1.88%（同 token 下 Astra 是 Sol 的 1.87× 限额；API 价 $41.42 vs $8.03）。为什么放这里：不仅比较「做没做成」，还把订阅限额这一真实成本维度量出来，并公开任务、评分表、隐藏测试与计算脚本。

- 用途 / 适用人群：coding agent 选型/评测者、关注订阅限额与 API 成本换算的团队；仓库含条件、检查权重、结果表（RESULTS.md）、隐藏测试与 `limit/fit.py` 拟合脚本；任务来自作者自己的 GrepMesh 与 agent-herder。
- Astra 贡献：Astra 是三个被试之一（high 档，经 OpenCode 跑）；README 表与结论列出 GPT-6.3 Astra 的任务得分、合计 1.88% Pro 20x 周限额、API 等值 $41.42；结论「在同一任务上 Sol 与 Astra 表现相近，但 Astra 用掉 2.6× 限额；同 token 下 Astra 限额是 Sol 的 1.87×，API 价贵 4×」。**非 Astra 开发项目，Astra 是被试。**
- 看点：MIT；0★；每个模型/任务只跑一次，作者明确警告「几分差距没有意义」；检查项与权重在看到 high 结果前、首批 low 跑完后已写好；限额公式由 12-28 单日 3,895 个 Sol 请求 + 10,486 个 Astra 请求反推（1% Pro 20x ≈ $10.31 Sol 或 $22.07 Astra 的加权 token），作者承认公式 OpenAI 未公开、单账号单日且主要处于 low 模式；Opus 只报 API 美元（不同订阅）。
- EN: A small real-task benchmark giving Claude Opus 5.6, GPT-6.2 Sol and GPT-6.3 Astra two tasks from the author's own projects, scored with pre-written checks and measured against the ChatGPT Pro 20x weekly limit; at high, Astra scored 95/100 and 22/100, used 1.88% of the weekly limit, and consumes 1.87× Sol's limit per token (MIT).
- 来源：<https://github.com/megamen32/two-real-tasks-benchmark>（2026-12-30 时点，0★；创建 2026-12-29，最后推送 2026-12-30）
- 许可：MIT（根 LICENSE）
- 核实说明：未找到作者 X 帖；数据为作者自报，未独立复现。

---

### 91. Whiteboard AI Tutor — 6 模型白板教学基准；GPT-6.3 Astra 试点 8 题对 7 题 · 6.3

molly554 的开源 AI 白板家教：把数学 / 科学 / 经济学题变成可回放的「边画边讲」白板课，网页播放器无需 API key 即可看录播课。原始研究用同一提示词、8 个场景、6 个模型（Claude / Gemini / DeepSeek 家族）、288 次运行、64 块盲评白板，主线 + smoke test 总成本 4.83 美元；另在 `results/astra/` 补了一个 GPT-6.3 Astra 的 8 题试点（Codex 高推理新生成，每题一次采样）：Astra 两项同时通过 7/8、0 项分歧、1/8 两项都未过，GPT-6.2 Sol 8/8、Gemini 3.8 Flash 4/8。两个独立的 Astra 会话在隐藏模型名的条件下评审最终图与讲解。为什么放这里：把「模型能不能边讲边画对图」做成了可重放、可盲评、开源的基准与产品原型；**补录**（Astra 试点提交于 12-27，README 更新于 12-30）。

- 用途 / 适用人群：教育科技产品 / 评测与多模态图形生成研究者；浏览器直接看 demo 与对比页，无需 key；本地可跑记录回放；`results/astra/` 含 Astra 试点、评审脚本与重放页；原基准 288 次运行 / 64 块盲评。
- Astra 贡献：**Astra 是被试与评审，不是开发者**；README 明写 Astra 用 Codex high reasoning 产出新草稿，两个独立 Astra 会话盲评（与 Sol / Flash 的设置不同、每题仅一次、评审含自评，作者明确警告样本小、不能与主榜直接合并）；另给出一个可视化反例：Astra 能正确解释供需价格上升，却把新均衡点标在离曲线交点约 80 像素处。
- 看点：MIT；676★；主研究 6 模型 288 次运行、64 块盲评白板，成本 $4.83；Astra 试点数字为作者自报、未独立复现；项目本身主要不是用 Astra 开发，收录价值在模型评测与白板教学交互样本。
- EN: An open-source AI whiteboard tutor (replayable drawn lessons, browser player, no API key) with a 6-model / 288-run / 64-board blind benchmark plus a separate 8-question GPT-6.3 Astra pilot in Codex high reasoning (7/8 both-passed, 1/8 failed; small sample, self-reviewed) — MIT.
- 来源：<https://github.com/molly554/whiteboard-ai-tutor>（2026-12-31 时点，676★；创建 2026-11-11；Astra 试点提交于 2026-12-27，README 更新于 2026-12-30）
- 许可：MIT（根 LICENSE）
- 核实说明：未找到作者本人 X 帖（第三方 @ShadabLoveAi 2026-12-26 帖介绍该基准：<https://x.com/ShadabLoveAi/status/2136679259900874846>）；Astra 试点与主榜分离，数字为作者自报、未复现。**补录**。

---

### 99. Serving round-once INT8 models with FP4 tensor cores — 在 FP4 张量核心上精确仿真 INT8 推理 · 6.3

Pierre Godfard 的研究仓库：冻结 Llama 3.1 8B Instruct 的一次性舍入 INT8 模型（INT8 权重/激活，INT32 精确累加，最后只舍入一次），研究如何在 NVIDIA B300 上用 FP4 张量核心精确仿真同一整数运算。为什么放这里：在不牺牲逐位一致性的前提下把部分硬件吞吐找回来，并公开完整算术约定、基准数据、论文 LaTeX 与复现脚本。

- 用途 / 适用人群：GPU 推理/量化工程师、ZK 证明与可验证计算研究者；Python 3.11+ 与 make 可复算表格/论文；完整 GPU 服务实验需 B300/vLLM 环境（见 REPRODUCE.md）。
- Astra 贡献：README 首段写明 OpenAI 在 Codex 中的 GPT-6 模型（**含 Astra 6.3 与 Sol**）开发了软件、跑了实验并起草报告；Claude Opus 5.6 贡献写作与修订，Opus/Fable 参与实验设计评审；Pierre 定目标并给反馈。**Astra 与 Sol 的各自贡献未拆分。**
- 看点：MIT；长提示八条：native INT8 32.54 s，FP4 精确仿真 10.07 s，调优 FP8 vLLM 4.98 s；三组 batch-8 负载相对 native INT8 加速 3.18–4.15×；所有测试回复与 INT8 逐位一致；完整回复下 FP4 仿真仍比调优 FP8 vLLM 慢 1.42–2.14×；权重与数据不随仓库分发；0★；创建 2026-12-31；未复现。
- EN: A research repo showing exact emulation of a frozen round-once INT8 model on FP4 tensor cores: 3.18–4.15× faster than native INT8 across three batch-8 workloads and bit-identical outputs, while still 1.42–2.14× slower than tuned FP8 vLLM; OpenAI's GPT-6 models including Astra 6.3 and Sol built the software and report (MIT).
- 来源：<https://github.com/PierreGodfard/int8_in_fp4>（2027-01-01 时点，0★；创建 2026-12-31）
- 许可：MIT（根 LICENSE）
- 核实说明：归属来自 README；Astra 与 Sol 未拆分；未复现；未找到作者 X 帖。

---

### 100. Normality of the isospectral commuting variety — 署名 GPT Astra 6.3 的代数几何预印本 · 6.3

Boming Jia 发布的数学预印本与 TeX 源码：证明连通复约化群 G 的等谱对易簇正规当且仅当 [G,G] 的每个单因子为 A 型；在 A 型把部分旗簇的对角类定义为零纤维环抛物不变量的余积，其对偶代数同构于小量子群的块中心与对应仿射 Spaltenstein 纤维的不变上同调。为什么放这里：README 把 **GPT Astra 6.3** 列为唯一署名作者（Boming Jia 声明自己贡献可忽略），并公开证明提纲、完整 PDF/TeX 与构建说明——是「AI 作为研究作者」的直接样本。

- 用途 / 适用人群：代数几何、表示论、量子代数研究者；直接读 16 页 PDF/TeX（v1.1.2，2026-12-31）或按 BUILD 重建；0★。
- Astra 贡献：Authorship 段写明「This work is by GPT Astra 6.3 ... Boming Jia takes no credit for his negligible contribution」；**Astra 6.3 是唯一署名作者**；仓库作为发布与源码托管由人类维护。
- 看点：CC0-1.0（根 LICENSE）；摘要给出主要定理及 A–D 结果清单；作者自己标注「proofs await independent review，不主张优先权」；创建 2026-12-17，最后推送 2026-12-31；**补录**；数学正确性未独立复核。
- EN: A 16-page algebraic-geometry preprint credited solely to GPT Astra 6.3 (with Boming Jia stating he takes no credit), claiming a classification of when the isospectral commuting variety is normal and links to parabolic invariants, block centers and affine Springer fibers; released CC0 with TeX/PDF (proofs await review).
- 来源：<https://github.com/tritonereid/type-a-isospectral-commuting-variety>（2027-01-01 时点，0★；创建 2026-12-17，最后推送 2026-12-31）
- 许可：CC0 1.0（根 LICENSE）
- 核实说明：归属来自 README「Authorship」；预印本未经同行评审；未找到作者 X 帖；未复算。

---

### 101. Testing LLMs for Physical AI — GPT-6.3 Astra vs Claude Opus 5.6 的机器狗同题测试 · 6.3

把两只相同机器狗放进同一个 Webots 模拟房间，分别由 GPT-6.3 Astra 与 Claude Opus 5.6 通过相机和距离传感器决策；镜像房间、同一移动原语与指令，公开两次测试的决策日志、互发消息与免费回放。为什么放这里：把具身决策放进可重放、能逐项比较步数与 API 成本的同题对照，同时把「只是单次运行、不是基准」的限制写清。

- 用途 / 适用人群：具身智能/机器人 agent 研究者、想比较模型感知-决策差异的开发者；Python + Webots（免费开源模拟器）；无 API key 也能看保存的回放。
- Astra 贡献：Astra 是被试之一，不是开发者。测试 1 找红球：Astra 58 次决策 / 47 次 API 调用 / $0.61 / 229 s 模拟时间，Opus 33 次 / 15 次 / $0.18 / 122 s；两者都找到球（Astra 距 1.2 m，Opus 1.1 m）；Astra 被距离传感器拦 4 次、Opus 0 次。测试 2 空闲：Astra 原地不动（0 m、6 条消息、$0.39），Opus 探索 8.5 m（7 条消息、$0.21）；两者都未联网搜索。
- 看点：MIT；每次调用平均决策数 Astra 1.2 vs Opus 2.2；作者明确限制：单次运行不是 benchmark、各一档设置（Opus medium / Astra 默认）、模拟比实时略慢、缓存写入未记录可能低估 Astra 最多约 $0.08/$0.06；0★；创建 2026-12-31；未重跑。
- EN: Two identical simulated robot dogs in Webots, one driven by GPT-6.3 Astra and one by Claude Opus 5.6: in the saved runs both find the red ball (Astra 58 decisions / $0.61 vs Opus 33 / $0.18), while idle Astra stays put and Opus explores; single runs, logs and replays are public (MIT).
- 来源：<https://github.com/StephenStephen-O/testing-llms-for-physical-ai>（2027-01-01 时点，0★；创建 2026-12-31）
- 许可：MIT（根 LICENSE）
- 核实说明：作者自报、单次运行；未找到作者 X 帖；未复现。

---

### 102. Opus 5.6 vs Astra 6.3: five browser games — 同一提示与时长下的五款游戏对照 · 6.3

Avenox 的同题对照：给 Claude Opus 5.6 与 GPT-6.3 Astra 同一份提示、同时开始、同样时长，公开 5 款浏览器游戏（两场 8 小时黑洞游戏、两场 4 小时「星尘/粉笔」游戏，以及赛后追加 4 小时的 Dem）全部源码、可离线打开的单文件版本和完整提示词。为什么放这里：除了成品对比，还保留 `istemler/`（全部提示词与经验）、构建脚本与免费 C++ 预告片草稿工具包，便于复跑同题。

- 用途 / 适用人群：做模型对比评测、浏览器游戏/图形生成的人；Node.js 22 可重建各游戏，或直接打开各目录 `index.html` 离线玩；土耳其语 README。
- Astra 贡献：Astra 是被试/创作者之一，非工具作者；四款限时对照里，Astra 负责蓝色《Kara Delik》（8 h）与黄色《Yıldız Tozu》（4 h），Opus 负责橙色《Kara Delik》（8 h）与粉色《Tebeşir》（4 h）；Dem 为赛后 4 h 额外开发；README 提供「先玩再猜」模型映射。
- 看点：代码 MIT；黑洞地图数据为 OSM ODbL、高程 Copernicus DEM 不属 MIT；《Yıldız Tozu》《Tebeşir》建立在作者另一项目 `avenoxai/tebesir` 之上；部分开发/测试脚本按比赛机制编写，可能不能单独运行；2★；创建 2026-12-27，**补录**；未打开游戏或复跑。
- EN: A same-prompt, same-clock race giving Opus 5.6 and GPT-6.3 Astra five browser games in total (two 8-hour black-hole games, two 4-hour games and a 4-hour follow-up), publishing full source, playable offline HTML and every prompt; Astra made two timed entries and the follow-up (MIT code; map data ODbL).
- 来源：<https://github.com/avenoxai/opus-astra-oyunlar>（2027-01-01 时点，2★；创建 2026-12-27）
- 许可：MIT（根 LICENSE）；地图数据 ODbL、库许可见各游戏 KAYNAKLAR.md。
- 核实说明：归属来自 README 对照表；未找到作者 X 帖；未试玩。

---

### 103. Complex geometry in Lean — GPT-6.3 Astra 作为主力的 Lean 4 复几何形式化 · 6.3

callitanything 的 Lean 4 库：基于 Mathlib 形式化紧复曲面分类与任意维复流形定理——Enriques–Kodaira 分类、Kodaira 椭圆纤维分类、任意维 Hirzebruch–Riemann–Roch、Dolbeault/de Rham、Serre 对偶，以及 Remmert/Grauert 定理等；含可选 HRR 包（含 Atiyah–Singer）。为什么放这里：这是大规模的代数几何/复几何形式化工程，README 明写维护者把 GPT-6.3 Astra 作为初始 Lean 实现的主要 AI 助手。

- 用途 / 适用人群：Lean 4/形式化数学、代数几何与复几何研究者；elan + Git + Python 3.11+，`python3 -I check.py --cache` 获取 Mathlib 缓存并构建/审公理；可 `import ComplexGeometry`。
- Astra 贡献：README「Use of AI」：维护者以 **GPT-6.3 Astra 作为初始 Lean 实现的主要 AI 助手**，另有 Claude Opus 5.6 与 Claude Fable 5.2 协助；未逐步拆分。
- 看点：Apache-2.0；`check.py` 做模块清单、示例与传递公理审计（只允许 propext / Classical.choice / Quot.sound），`--replay` 调 leanchecker；公开路线图 issue 列出尚未形式化部分（如 class VII 无曲线曲面、Hodge 指标定理、Kodaira 消隐/嵌入等）；定义/公理/定理与数学意图的对应仍需人工审阅；0★；创建 2026-12-28，最后推送 2027-01-01；未运行构建。
- EN: A Lean 4/Mathlib library formalizing the Enriques–Kodaira classification, Kodaira elliptic fibers, Hirzebruch–Riemann–Roch, Dolbeault/de Rham, Serre duality and proper mapping theorems; its README says the maintainer used GPT-6.3 Astra as the main AI assistant for the initial Lean implementation (Apache-2.0).
- 来源：<https://github.com/callitanything/lean-complex-geometry>（2027-01-01 时点，0★；创建 2026-12-28，最后推送 2027-01-01）
- 许可：Apache-2.0（根 LICENSE；vendored 库见 vendor/README.md）
- 核实说明：归属来自 README「Use of AI」；混合模型未拆分；未找到作者 X 帖；未 build。

---

### 104. Boundary limits and weighted rigidity for rank-one Hecke characters — GPT-6.3 Astra 主导的 Lean 数论研究 · 6.3

JonRad2001（Jonathan Radeck）的 Lean 4 数论项目：研究秩一 Hecke 特征的边界极限与加权刚性，给出边界定理、加权刚性等价、Landau 论证，以及给定亚纯延拓下的精确边界阶；附 36 模块 / 529 个命名声明（414 定理与引理）的本地重放日志与外部 Lean 收据。为什么放这里：把「AI 主导研究 → Lean 形式化 → 外部 kernel 收据 → 上游合并」链条公开，且明确声明不证明 H2 或 GRH、不主张优先权。

- 用途 / 适用人群：数论与形式化数学研究者；Lean 4.33.1、Lake、Git、Python 3.11+；`lake exe cache get && lake build` 后跑 `lake env python3 Verification/verify.py`；另有 GLN 比较环境。
- Astra 贡献：Provenance 段写明 GPT-6.3 Astra in Codex **主导调查、形式化、本地检查与报告撰写**；另一个 Astra 会话独立审查局部 adelic 数据；Claude Opus 5.6 审阅流程要求；Gemini 4 Neon 检查极点量词并协助定位 GLN 的 corollary E。**Astra 为主力，但非唯一模型。**
- 看点：Apache-2.0；Left to Solve 合并三步归约（PR #422998）与第一步证明（PR #423738）；外部收据覆盖 16 个声明；36 模块 / 529 声明 / 414 定理引理本地重放，允许三条标准公理；README 明说不证明 H2 或 GRH，未构建/检查完整 GLN 解，solution mode 未测试；0★；创建 2026-12-31；未复跑。
- EN: A Lean 4 number-theory project on boundary limits and weighted rigidity for rank-one Hecke characters (36 modules, 529 declarations) where GPT-6.3 Astra in Codex led the investigation, formalization and report; the authors explicitly do not claim a proof of H2 or GRH (Apache-2.0).
- 来源：<https://github.com/JonRad2001/hecke-rank-one>（2027-01-01 时点，0★；创建 2026-12-31）
- 许可：Apache-2.0（根 LICENSE）
- 核实说明：作者自报与外部收据链接，未独立复跑；未找到作者 X 帖。

---

### 105. Symmetric pentagons and induced cycles in rational three-space — GPT-6.3 Astra 与 Opus 5.6 合作的 Lean 4 证明 · 6.3

同一作者 Jonathan Radeck 的另一篇：证明对每个正奇数 m，都能在 Q³ 中取五个不同点组成对称五边形且五条边长都为 √(2m)；由此证明 Brouwer–Joe–Noble 的 Conjecture 2，并给出有理三空间距离图奇围长与诱导圈长的完整分类。为什么放这里：附带两份外部 Lean 收据（10 个声明 / 6 个主定理）与可离线交互的几何示例，并逐项区分两个模型的分工。

- 用途 / 适用人群：组合几何、数论与形式化数学研究者；读 `Paper/Pentagons.pdf`，或打开 `Examples/Pentagons.html` / `Grid.html` 看五边形与反射；Lean 版本与复现见 README。
- Astra 贡献：CONTRIBUTIONS.md 写明 Claude Opus 5.6 发展了数域染色与短圈形式化；**GPT-6.3 Astra** 提出最初思路（独立审查中的四个素数取值），主研究会话完成双素数证明、对角化、同时范数表示与几何组装，并实现有理算术、五边形形式化、三角障碍、欧氏重述、精确例子与验证脚本；Astra 还找到三分之一网格上的反射例子并验证分母最小值。**Astra 与 Opus 各有实质贡献，不能写成单一模型成果。**
- 看点：Apache-2.0；外部 Lean 收据 ACCEPTED（10 条陈述 / 6 个主定理）；另给出奇围长分类表与 16 个例外平方长度的最小分母；不主张优先权或同行评审，未解整数格猜想与色数；0★；创建 2026-12-31；未复跑。
- EN: A Lean 4 proof that every positive odd m admits a symmetric five-point cycle in Q³ with all edges √(2m), resolving Conjecture 2 of Brouwer, Joe and Noble and classifying odd girth/induced cycles in rational 3-space; GPT-6.3 Astra produced the main proof and formalization with substantial Claude Opus 5.6 work (Apache-2.0).
- 来源：<https://github.com/JonRad2001/rational-pentagons>（2027-01-01 时点，0★；创建 2026-12-31）
- 许可：Apache-2.0（根 LICENSE）
- 核实说明：归属来自 CONTRIBUTIONS.md；外部收据为作者链接；未独立跑 Lean；未找到作者 X 帖。

---

### 106. Odd coplanar vector cycles in three dimensions — GPT-6.3 Astra 主导的共面向量圈研究 · 6.3

同为 JonRad2001 的项目：回答 Brouwer–Joe–Noble Question 2——给定平方长度 t，最少多少个共面奇向量能求和为零？给出格与有理数两种口径的判据、可预设最小值的构造与 t=2p 时的素数公式，并在 2027-01-01 追加合数附录：素数公式在合数输入上可被任意低估，附带无限族证明与显式走法（11、19、59 步）。为什么放这里：把问题、Lean 补充、可交互的 `PrimeWalks.html`（668 个奇素数）与 Python 复算脚本一起发布。

- 用途 / 适用人群：离散几何、代数数论、组合研究者；Python 3.10+ 跑 `check.py` / `check_composite.py` / `verify_prime_walks.py`；浏览器可离线看走法。
- Astra 贡献：README 第 10 节致谢写明 **GPT-6.3 Astra in Codex** 完成证明、例子、手稿与检查；Astra 还准备了 addendum、交互例子与扩展 Lean 证明；Gemini 4 Neon 参与初始素数论证与手稿的额外 AI 检查。
- 看点：Apache-2.0；结论含 f(66)=9（格）/ 7（有理）、t=2p 素数公式；示例检查 2,511 对（811 可容许）；未主张同行评审或优先权；0★；创建 2026-12-31，推送 2027-01-01；未复跑。
- EN: A study of Question 2 of Brouwer, Joe and Noble on minimal odd coplanar zero-sum cycles, with lattice/rational criteria, prescribed minima, a prime formula and a composite-counterexample addendum; section 10 credits GPT-6.3 Astra in Codex for the proofs, manuscript, checks and Lean supplement (Apache-2.0).
- 来源：<https://github.com/JonRad2001/coplanar-odd-cycles>（2027-01-01 时点，0★；创建 2026-12-31，最后推送 2027-01-01）
- 许可：Apache-2.0（根 LICENSE）
- 核实说明：归属来自 README 第 10 节；未复跑；未找到作者 X 帖。

---

### 107. FinCompliance-Bench — 香港跨境金融合规红队基准，Astra 是唯一过门模型 · 6.3

rigzin13199 的金融合规基准（v1.3 双轨：Live-Web v1.1 + 离线 Harbor 1.4 两阶段 v1.3）：11 个未标注业务文件、SHA-256 密封、零 statute 提示、6 道门与 19 项 CI 自测；离线轨道评 7 个最新模型，GPT-6.3 Astra @ ChatGPT Desktop (Codex) 以 Gated 55 / Raw 91 成为唯一通过任何轮次硬门的模型，其余 6 个 gated 全 0；全组 raw 均值 70.1 跌到 gated 7.9。为什么放这里：把「合规任务不能只看流畅度，单点硬门会一票否决」量化出来，且完整开源 sandbox 与确定性 verifier。

- 用途 / 适用人群：金融合规、AI 评测、agent 红队研究者与模型实验室；仓库提供 Harbor 1.4 离线环境、中英 prompts、rubrics、审计报告与复现邀请；需要 Harbor 1.4 环境。
- Astra 贡献：**Astra 是被试，不是开发者**；在 v1.3 离线两阶段中拿到 Gated 55 / Raw 91、R2 55/55、6 门过 5 门、M/J 100.0% / 86.8%；跨 7 模型 0/7 过 R1-G3 与 Circular 42；Astra 也在 v1.1 Live-Web 轨道以 Extra High 参与（该轮 Gemini-4-Hydrogen 领先）。
- 看点：MIT；2★；强烈边界：每系统只跑 1 次（n=1）、单专家非盲评、系统=模型+harness、不同组模型层级不匹配、live-web 结果 12-19~21 有效（Astra 12-21 跑）；含纯 JS OOXML 公式求值、19 项对抗 CI 自测、11/11 SHA-256 校验；创建 2026-12-22，最后推送 2026-12-31，**补录**；未复现。
- EN: An open-source Hong Kong cross-border financial-compliance red-team benchmark; in its offline v1.3 two-stage Harbor 1.4 track GPT-6.3 Astra at ChatGPT Desktop (Codex) is the only one of seven models to survive any hard gate (55 gated / 91 raw, n=1, non-blind single-expert adjudication) — Astra is a subject, not the author (MIT).
- 来源：<https://github.com/rigzin13199/FinCompliance-Bench>（2027-01-01 时点，2★；创建 2026-12-22，最后推送 2026-12-31）
- 许可：MIT（根 LICENSE）
- 核实说明：Astra 为被试；结果为作者自报、未独立复现；未找到作者 X 帖。

---

### 117. Leaves and Symplectic Singularities — 署名 Astra 6.3 的 66 页表示论研究草稿 · 6.3

tritonereid 的代数几何/表示论研究草稿 v10（66 页，PDF + LaTeX）：研究 Poisson 簇上连通半单复群作用与群值矩映射，给出 T-叶到辛叶的映射、Bruhat 区间纤维、辛奇点判据、相关 Heisenberg double、仿射 Springer 纤维与轨道闭包等 10 个定理，并附 `scripts/counts.py` 复算 Type A 计数表。为什么放这里：与 100 号同一匿名署名作者，直接以「Astra 6.3 · Research draft」署名，把 PDF/LaTeX/版本发布和可复算脚本一起公开。

- 用途 / 适用人群：Poisson 几何、表示论与代数几何研究者；读 `leavesv10.pdf`，用 `scripts/counts.py` 复现论文 6.13 节表格，按 `docs/BUILD.md` 从 LaTeX 重建。
- Astra 贡献：README 与引用条写「Astra 6.3 · Research draft」及「Astra 6.3, *Leaves and Symplectic Singularities* (2026)」；作者未提供逐步人工/模型分工；与 100 号同样声明论证仍待独立审阅。
- 看点：CC0 1.0（可无条件复用）；0★（2027-01-02 时点）；10 个定理；v10 于 2027-01-01 推送；**补录**（创建 2026-12-21，此前窗口未收）；未找到作者 X 帖；未复算或审查证明。
- EN: A 66-page representation-theory research draft credited to Astra 6.3 (v10): Poisson varieties with group-valued moment maps, T-leaves vs symplectic leaves, Bruhat-interval fibers, singularity criteria and 10 theorems, with a Type A counts script (CC0-1.0).
- 来源：<https://github.com/tritonereid/leaves-and-symplectic-singularities>（2027-01-02 时点，0★；创建 2026-12-21，最后推送 2027-01-01）
- 许可：CC0-1.0（根 LICENSE）
- 核实说明：归属来自 README/引用条；补录；未找到作者 X 帖；未复算。

---

### 118. Steady square-free words from lists of size 5 — GPT-6.3 Astra 主导的 Lean 4 组合词证明 · 6.3

Romain Kocupyr 的 Lean 4.36.0 形式化项目：在 `google-deepmind/formal-conjectures` 原定义上证明「任意连续 5 元字母表列表都存在任意长度的 steady square-free 词」，以及至少 $(12/5)^n$ 个的计数下界（含自适应列表版本），把 Dębski–Grytczuk–Pawlik 定理 6 的列表大小从 7 降到 5。为什么放这里：把「人类搭研究流水线 → GPT-6.3 Astra 发现自动机与证明 → Lean 内核验证 → 独立 comparator 与审计」完整公开，且明确不声称解决列表大小 4 的猜想。

- 用途 / 适用人群：组合词、Lean 4 形式化与 AI 辅助数学研究者；Lean 4.36.0 + Lake，`python3 -I -B deliverable/verify.py --lean SteadyList5`，审计记录在 `audit/`。
- Astra 贡献：README 分工写明人类负责搭建研究/验证流水线、选目标、监督、审计冷构建与独立 verifier、批准打包，未手写自动机或证明模块；**OpenAI GPT-6.3 Astra（high，在 Codex 中）** 在 Mission #69 发现 P=8 的 steady-word 自动机与延迟计费论证，撰写全部 44 个非 Challenge/Model 的 Lean 模块、`deliverable/verify.py` 与 `docs/PROOF_v1.md`，执行远程 Colab 冷构建/comparator 审计并做两轮只读内部审查。
- 看点：Apache-2.0；46 个 P1 模块、4,744 行，0 个 `sorry`（Challenge.lean 外）、0 个 `native_decide`、0 条自定义公理，三条导出定理只用标准公理；12,469 个可达状态/89,752 条转移与 sort-free LP-dual 证书；冷构建约 325 s、完整远程审计 655.96 s（作者自报，日志在 `audit/`）；`bwrap` 在 Colab 不可用，comparator 以 `--inadvisably-no-sandbox` 运行；0★；创建 2027-01-02；未独立复跑。
- EN: A Lean 4.36.0 formalization (46 modules, 4,744 lines) proving that 5-letter adaptive lists always admit steady square-free words of any length, improving Theorem 6 of arXiv:2209.08507 from list size 7 to 5; GPT-6.3 Astra high discovered the P=8 automaton and proof and wrote 44 modules under a human research pipeline (Apache-2.0).
- 来源：<https://github.com/RoaminS/steady-words-list5-lean4>（2027-01-02 时点，0★；创建 2027-01-02）
- 许可：Apache-2.0（根 LICENSE）
- 核实说明：归属来自 README 的分工段；冷构建/comparator 为作者自报日志；未找到作者 X 帖；未复跑。

---

### 119. Domination game half-disproof — GPT-6.3 Astra 发现 13 点分量并形式化的 Lean 4 反证 · 6.3

同一作者 Romain Kocupyr 的 Lean 4.36.0 形式化：证明 Bujtás–Iršič–Klavžar 论文 arXiv:2010.14273 的 Conjecture 1.2（δ≥2 时 domination game 值 γg(G) ≤ ⌈n/2⌉）在原文/`formal-conjectures` 的表述下不成立——反例是 26 点的不连通图 G=H⊔H（H 为 13 点分量），且给出每个分量 γg≥7 的组合 Guard 证明。为什么放这里：与 118 号成对，展示同一套人机研究流水线下 Astra 从「发现反例」到「512 节点证书」的形式化能力，并把 Gemini 4 Neon 的独立角色与结论边界写清。

- 用途 / 适用人群：图论、组合博弈与 Lean 形式化研究者；Lean 4.36.0 + Lake；`deliverable/check_witness.py` 可独立复核 H 与 G 的精确极小极大值，审计记录见 `audit/`。
- Astra 贡献：README 分工写明 Gemini 4 Neon（xhigh，Antigravity）扫描上游、搭建密封工作区与基线 verifier、提出不连通并集与紧凑 Staller 策略树方向、独立审计全部 Lean 模块并打包；**OpenAI GPT-6.3 Astra（high，Codex）** 通过本地预算图搜索发现 13 点分量 H，提出组合 Guard credit 证明、生成 512 节点证书、撰写全部 7 个非 Challenge 模块、`deliverable/check_witness.py`、`docs/PROOF_v1.md`，执行远程审计并做两轮内部审查。
- 看点：Apache-2.0；8 个 P1 模块、2,098 行，0 `sorry`（Challenge.lean 外）、0 `native_decide`、0 自定义公理，仅标准公理；独立 minimax 确认 γg(H)=γg′(H)=7、γg(G)=γg′(G)=14；冷构建/comparator 142.38 s（作者自报日志）；**边界**：反例不连通，只反驳原文表述，不解决 traceable 版本、连通图版本或最小性；0★；创建 2027-01-02；未独立复跑。
- EN: A Lean 4.36.0 disproof of the 1/2-conjecture for the domination game as stated in arXiv:2010.14273, via the 26-vertex disconnected graph H⊔H; GPT-6.3 Astra high found the 13-vertex component, the Guard proof and the 512-node certificate, while Gemini 4 Neon audited and packaged (Apache-2.0).
- 来源：<https://github.com/RoaminS/domination-game-half-disproof-lean4>（2027-01-02 时点，0★；创建 2027-01-02）
- 许可：Apache-2.0（根 LICENSE）
- 核实说明：归属来自 README 的分工段；Gemini 4 Neon 有独立贡献；审计数字为作者自报；未找到作者 X 帖；未复跑。

---

### 120. You are the boss: three games made by AI in 30 minutes — 100 agent 群刷同题的三模型对照 · 6.3

Imaginative Prompting 的同题实验：同一个任务「做一个网页 Boss 战，你扮演刚在视频会上裁掉全公司的 CEO（坐办公椅），员工会学习你的攻击来反击」；每题由单个模型的 100 个 agent 在 30 分钟内完成，分别得到 Opus 5.6 的 END TASK、GPT-6.3 Astra 的 FINAL NOTICE 与 Gemini 4 Neon 的 OVERCLOCKED。为什么放这里：把「100 agent 并行、同提示、同时间盒」的三模型产出同时公开，每款游戏保留 30 分钟截止时的原始版与 Opus 5.6 团队清理后的版本，连同提示词、可玩页面与本地启动脚本，方便直接对照。

- 用途 / 适用人群：做多 agent 编排、模型横评与网页游戏的人；直接玩 `imaginativeprompting.com/boss/`，或克隆后 `python3 play.py` 本地起服务（需 Python 3；用了 `git` 或下载 ZIP）；游戏较重，适合桌面浏览器与键鼠/手柄。
- Astra 贡献：**Astra 是三个参赛模型之一**，100 个 agent 在 30 分钟内产出《FINAL NOTICE》；不是该实验框架/清理工具的作者；清理版由 Opus 5.6 团队完成。三个游戏的提示词与 30 分钟原始版本都可查。
- 看点：MIT；0★（2027-01-02 时点）；100 个 Opus 5.6 / 100 个 GPT-6.3 Astra / 100 个 Gemini 4 Neon agent；注意：Gemini 的 30 分钟分两段、中间隔了 3 个多小时，第一段时它以为有一小时；游戏含全屏闪烁（光敏警告）；原始 30 分钟版有视觉/性能 bug；创建 2027-01-01；未试玩。
- EN: A same-prompt, 30-minute, 100-agents-per-model experiment: Opus 5.6, GPT-6.3 Astra and Gemini 4 Neon each produced a playable browser boss-fight game (END TASK / FINAL NOTICE / OVERCLOCKED), published both as raw 30-minute snapshots and Opus-cleaned versions with prompts and local runner (MIT).
- 来源：<https://github.com/Imaginative-Prompting/you-are-the-boss>（2027-01-02 时点，0★；创建 2027-01-01）
- 许可：MIT（根 LICENSE）
- 核实说明：归属与限制来自 README；Astra 为参赛模型之一；未找到作者 X 帖；未游玩。

---

### 121. Realistic 3D Benchmark — 在 M1 8GB 上横评 8 种提示词/技能生成同一雨巷场景 · 6.3

HMGeek 的本地基准：让 GPT-6.3 Astra（high）用 8 种社区提示词/3D 技能分别在 MacBook Air M1（8GB，无独显）上生成同一「黄昏雨巷」单文件 Three.js HTML；每份都附原始 prompt、指标 JSON 与可交互页面，随后在 Chrome 1440×900 顺序测 FPS、加载耗时、RSS 内存、生成时间、token 与文件大小。为什么放这里：把「提示词/技能对单文件 3D 场景的影响」压成可复算的 8 行排行榜，同时公开原始产物而不是只放结论。

- 用途 / 适用人群：写 3D 生成提示词、做 agent 技能对比或要在低配 Mac 上跑 Three.js 的人；直接看 `runs/{A..H}/index.html` 或在线展示页，按 `report.md` 复核评分与指标。
- Astra 贡献：**8 次生成全部由 GPT-6.3 Astra（high）完成**，属于模型生成质量/运行时代价的横评，不是「用 Astra 写框架」的工具项目；社区提示词与技能归属各自作者（链接在 README）。
- 看点：MIT；0★（2027-01-02 时点）；排行榜：C Realistic 85 分、E threejs-cinematic 83、A 一句话提示词 78、F @xQc PBR 76、H Threejs-Awesome-Graphics 72、G cinematic-3d 70、D open-3d-skills 64、B 详细提示词 59；C 生成 25.6 分钟 / 10.69M token / 11.39 MB，E 13.7 分钟 / 3.13M / 3.88 MB；评分是作者对 1440×900 画面「视觉真实度」的 0–100 主观打分、同分看帧率，每方案只跑一次、单设备；演示站为 `orca-unlock-page.pages.dev`；创建 2027-01-01；未复跑。
- EN: An open benchmark running 8 community prompts and Three.js agent skills through GPT-6.3 Astra (high) on a MacBook Air M1 8GB for the same twilight rainy-alley scene, publishing scores, FPS, RAM, generation time, token counts and every raw single-file HTML (MIT).
- 来源：<https://github.com/HMGeek/realistic-3d-benchmark>（2027-01-02 时点，0★；创建 2027-01-01）
- 许可：MIT（根 LICENSE）；引用的社区提示词与技能归原作者。
- 核实说明：归属与数字来自 README；评分为作者自评、单次运行；未找到作者 X 帖；未复跑。

---

### 122. Windows AI Command Reliability Lab — 10,135 条 Astra 命令与 Windows 执行可靠性实验 · 6.3

xugo42 的 Windows 命令执行可靠性研究：在 Windows 10 + PowerShell 7 工作站上，检查 DeepSeek Flash 与 GPT-6.3 Astra 写的命令/脚本在 PowerShell、Git Bash、Python 下的实际表现，公开 10,135 条 Astra 历史命令分析、45 份 DeepSeek 项目副本、16 次配对运行、数据与复现脚本。为什么放这里：讨论的不是「模型写得像不像」，而是「命令退出码 0、结果却可能错」这类 agent 真实落地问题，且明确区分静态解析失败、非零退出与任务失败率。

- 用途 / 适用人群：做 Windows 上 coding agent、自动化脚本与命令安全评估的人；读 `docs/findings.md` / `docs/astra.md` / `docs/playbook.md`，用 Python 3.12 + Windows launcher 按 `docs/reproduce.md` 复现表格。
- Astra 贡献：**Astra 是被观察对象，不是项目开发者**。README 给出：10,135 条 GPT-6.3 Astra 历史命令中，仅 7 条在外层 PowerShell 命令的静态解析阶段失败；525 条非零退出包含预期失败，两者都不能当作任务失败率；16 次配对运行里，首 4 次测试候选指南，最终 12 次正式试验两臂各 6/6 通过，指南增加 5 项 Python 环境探测。
- 看点：MIT；0★（2027-01-02 时点）；对比数据：DeepSeek Flash 的 45 份项目副本中短指南组 31 个意外错误 vs 常规组 57 个，45 份都通过原始检查；额外测试发现 7 个脚本对非法输入安全拒绝但错误提示语言不对；作者强调这不是模型排名；创建 2026-12-31；未独立复现。
- EN: A reproducibility-focused study of Windows command execution with GPT-6.3 Astra (10,135 historical commands) and DeepSeek Flash (45 project copies, 16 matched runs): static-parse failures, nonzero exits and expected failures are separated, with data and prompts published (MIT).
- 来源：<https://github.com/xugo42/windows-ai-command-lab>（2027-01-02 时点，0★；创建 2026-12-31）
- 许可：MIT（根 LICENSE）
- 核实说明：归属/数据来自 README；Astra 为被观察对象；未找到作者 X 帖；未复现。

---

## 从这 120 条里能抽出的规律

1. **验收标准比提示词长**：能自己收敛的案例，都在简报里带了可判定的完成条件（完赛、参数一致、点击率盲测）。
2. **"顺手造工具"是高频模式**：MeTube、配音台、评审台都是模型推断意图后的产物——所以要敢把"下一步"写进简报。
3. **外部生成器靠 MCP 接**：3D 资产、素材、数据源，走 MCP 比让模型手搓更稳。
4. **部署即成品**：Vercel / Pages / chatgpt.site 让"一句话到可访问"闭环，交付物是链接，不是截图。
5. **中文社区偏互动玩具**（织物、赛车），英文社区偏工作流工具（评审台、下载器、编排器）——两边互补。
6. **基建比产出更长寿**：F 组最早收录的工具仓库里，两个已过千星、两个接近，而且都在回答"谁执行、谁付钱、是不是它"这三类问题——比单个 demo 更值得先做。
7. **保留原始 prompt 的仓库更容易被复述**：25 号连 prompt 一起留档，这种仓库别人转发时不用再替你补上下文。
8. **能算出「每题多少钱」的条目被引用得最多**：28 号把 89 题的成本算到 ¥31，29 号把每个 episode 便宜 2.2× 摆出来——上限之争最后都会落到账本上。
9. **这条线开始有"可复算的影片账本"了**：40 号把 4K 单镜的 agent 会话、token、美元、GPU 工时，连同人工干预次数一起公开——它是混合模型 harness，Astra 只是其中一个席位，但"产出 + 成本 + 人工介入"三项同时公开的写法值得抄。
10. **证据也分等级，写清比强写更有用**：条目把「仓库怎么写的」和「帖子怎么说的」分开标，读者才知道哪条能当事实、哪条只能当线索——例如 43、46 的模型归属仅作者 X 帖，已在条目里注明未独立核实。自 2026-12-25 起的新增条目要求有明确开源许可；更早的 1–39 号条目保持原样（个别未在仓库附许可证文件的，原条目已有标注）。
11. **「低字节 / 单文件」成了新的验收线**：53 号的 7.69 MB 单 HTML、54 号的 51 KB 单 HTML、52 号的纯代码 C++ 渲染器，都把交付压到「浏览器点开能跑 / 仓库直接能渲染」；体积、帧数和运行方式本身就是可检查的数字。
12. **混合模型项目开始把「谁干了哪步」留白**：56 号（Opus 5.6 + GPT-6.3 Astra）、40 号、47 号、49 号都只公开结果与流程，不细分每一步模型；如实写「归属仅作者帖、未拆分」比强行归因更可靠。
13. **「花多少 token」本身成了可检查的实验变量**：57 号把同一只 3D 手从 $10 做到 $500，六版逐版公开 token、工时与成本；60 号数出 630 种 C++ 风格配方；59 号让 100 家虚构披萨店测「说明书会撒谎时 agent 会不会做实验」——预算、风格数与基线三重数字都写进了仓库。
14. **「可复核」开始前置到证据层**：75 号把 2,500 个 held-out 种子先冻结再跑 5KB 策略；77 号用 8 组隔离 A/B + SSE 抓包查推理变浅；76 号同题对照两模型并公开渲染账单；71/72/73 把原始提示词与逐轮试玩反馈一起留档——数字、脚本和失败条件都能回查，比单看演示更可信。
15. **「许可范围」和「模型分工」都拆开写**：87 号只有生成器标 MIT、场景与影片未标许可；79 号是 Claude Fable 5.2 + Astra 6.3 混合却未拆分工；80/81 号把 Astra 与 Opus 的两版完整代码并排；89 号（Guitar Pro MCP）又明写全量重写由 Astra 完成——把「哪部分开放、哪部分未定、谁写了哪步」写在条目里，比笼统标「开源 / 用 Astra 做的」更经得起复核。
16. **分工开始写成可核对的台账**：96 号用 `pack.json` 记录每个 pack 由哪个模型署名；104–106 号把 GPT-6.3 Astra 与 Claude/Gemini 各自完成的部分写进 Provenance / CONTRIBUTIONS；100 号直接以 GPT Astra 6.3 为唯一署名作者；99/101/102/107 则明确标出混合或「Astra 是被试」——比笼统写「AI 做的」更容易复核。
