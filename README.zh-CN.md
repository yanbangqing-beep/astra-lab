# Astra Lab

**把别人用 GPT-6.3 Astra 做成的开源项目、工具和派单写法，收成一份能直接复用的索引。** 每条都带来源；能确认许可证的写明，许可不明如实标注「未标注」；2026-12-25 起新增条目必须有明确开源许可。中文版在这里，英文主入口是 [README.md](README.md)。

> 更新：2027-01-02 · 120 条（74 个案例 + 22 个工具与基建 + 24 条研究与测试）· 5 个简报模板 · 每条都带来源 · 最新 15 条（108–116 案例 / 117–122 研究）

模型于 **2026-12-11** 发布，在 ChatGPT、Codex 和 API 上线（模型名 `gpt-6.3-astra`）。这个仓库不追新闻，只收集**能被再次派活的样本**：别人做成了什么、用了什么栈、简报怎么写的、怎么判断做完了。数字默认是作者自报、我们未复现；核过的会写明。

给 agent 读的版本：[`llms.txt`](llms.txt) — 全部 120 条压成一页，含分组、文件说明与引用规则。

**本页导航**：[项目索引](#项目索引) · [最新收录](#最新收录) · [五条上手路径](#五条上手路径) · [简报模板 A–E](#简报模板-ae) · [一个例子](#一个例子从我想做到派单) · [收录标准](#收录标准) · [更新节奏](#更新节奏) · [许可](#许可)

---

## 项目索引

完整说明（要点、英文一句、来源、模型归属与许可口径）在 [项目库](catalog/02-projects.md)。**项目名直达真实仓库**；没有仓库的，项目名直达原始来源（作者帖、实测文章、官方发布页或可玩 demo）。**许可**只在确认时写；「未标注」表示该条目没有可确认的许可。1–39 号条目按收录时原样保留。

### A · 评审台与小工具

| Project | Description | License |
| --- | --- | --- |
| [MeTube](https://willfrancis.com/gpt-6-3-astra-review/) | 盲测 YouTube 选题：把候选标题封面混进真实信息流 | 未标注 |
| [ReelDrop](https://willfrancis.com/gpt-6-3-astra-review/) | Mac 上的 YouTube 下载器，一句话要求、约十分钟产出 | 未标注 |
| [配音工作台](https://willfrancis.com/gpt-6-3-astra-review/) | 先自由语速录音，再让模型把动画与字幕对齐到实际时间点 | 未标注 |
| [Academic Figure Generator](https://github.com/Fanglei-Liu/Academic-Figure-Generator-OpenAI) | 论文段落 → 可编辑科研示意图（本地 SVG/PDF/draw.io） | 未标注 |
| [Orbit](https://github.com/ashhart/Orbit) | 原生 iPhone/iPad 电脑遥控台：屏幕共享、SSH、SFTP、tmux 工作区、Tailscale 与 Watch 小组件；作者称 GPT-6.3 Astra 通宵做出（README 未点名模型） | MIT |
| [nearlyMac](https://github.com/laqfromchina-maker/nearlyMac) | 用 Rust 给 Windows 10/11 加 macOS 风格桌面层：程序坞、访达、台前调度、菜单栏、内置应用与 WinGet App Store；由 GPT-6.3 Astra 辅助开发 | MIT |
| [MX-Motion](https://github.com/DillaJS/MX-Motion) | Windows 高刷屏上的指针与窗口拖动平滑：把低回报率鼠标插值到最高 1,000 Hz，内置前后对比测量；README 称原始代码全部由 GPT-6.3 Astra 写成 | 0BSD |
| [Opensky](https://github.com/saadkamal/opensky) | 开源桌面语音/文字 AI 代理（macOS / Windows / Linux）；README 称 GPT-6.3 Astra 在 Codex 中写应用与测试、降语音延迟并打包三平台构建 | MIT |
| [Ringstrain](https://github.com/MeowCata/ring-strain-calc) | SMILES 环张力能计算器：查表 + AIMNet2 开环计算 + CSV/HTML 报告；仓库描述称完全由 GPT-6.3 Astra Persistent 1h20m 完成（README 未点名） | MIT |
| [Home Loom](https://github.com/jessica-taylor/home-loom) | River 1 Base 浏览器分支续写工作台；作者 X 帖称让 Astra 6.3 做的，README 未点名模型 | MIT |
| [AI Home](https://github.com/Xxxd233/AI-Home) | 多居民 AI 陪伴小屋后端：可修订记忆、全屋预算预留、串门许可与回家近况；作者称代码由 GPT-6.3 Astra 协助完成 | Apache-2.0 |

### B · 浏览器游戏与 3D 场景

| Project | Description | License |
| --- | --- | --- |
| [Storm Passage](https://willfrancis.com/gpt-6-3-astra-review/) | 一句提示约 18 分钟出一个浏览器可玩的暴风雨帆船游戏 | 未标注 |
| [Inside Music Studio](https://willfrancis.com/gpt-6-3-astra-review/) | 把 Demucs 拆出的 6 轨做成可飞进去的 3D 地形 | 未标注 |
| [织物实验室 filament](https://x.com/liyue_ai/status/2126338898959958133) | 可以上手撕的布料互动游戏，中文案例 | 未标注 |
| [Melee Royale](https://x.com/neelmango/status/2099529789833113601) | 25 年前的 GameCube 游戏改成 100 人网页大逃杀 | 未标注 |
| [四驱车游戏 storm-race](https://x.com/BubuStd/status/2096587056755638553) | 童年 IP《爆走兄弟》的 Three.js 可玩复刻 | 未标注 |
| [单文件海洋生存游戏](https://x.com/TokenGremlin/status/2123973599488798865) | Blender 资产 → Three.js → 一个自包含 HTML | 未标注 |
| [3D 飞行游戏 + Hyper3D Rodin](https://x.com/alex_prompter/status/2101609011238060251) | Hyper3D Rodin 经 MCP 接进 Codex，模型自建 3D 模型并组装游戏 | 未标注 |
| [One Shot 游戏两连测](https://github.com/Ayi1337/gpt6-astra-one-shot-games) | 两次 one-shot 出游戏，原始 prompt 与产物一起公开 | 未标注 |
| [Gensokyo-3D](https://github.com/Chaotic-Pendulum/Gensokyo-3D) | 程序化生成的东方幻想乡：33 区、2,863 间可开门室内 | MIT |
| [salmon-run](https://github.com/petergpt/salmon-run) | 一片三文鱼在 WebGPU 里逆流而上，含 30 秒短片 | MIT |
| [DUT-Modeling](https://github.com/ruihong1109-ctrl/DUT-Modeling) | 24 小时持续模式，从空场景重建大连理工凌水校区 | 代码 MIT / 模型 CC BY 4.0 |
| [astra-char-motion](https://github.com/keijiro/astra-char-motion) | 没有动捕和动画片段，让机器人走路打拳 | 未标注 |
| [blind-crest](https://github.com/zavrenn/blind-crest) | 头盔视角的 Three.js 摩托车竞速（1.87 km、三车、180 Hz） | MIT |
| [micro-voice-isolation](https://github.com/MrFruitDude/micro-voice-isolation) | Rust 流式语音隔离：只留离麦克风最近的人（Astra 归属仅作者 X 帖，仓库无字样） | Apache-2.0 |
| [羌塘无人区（Changthang Drive）](https://github.com/www222fff/changthang-drive) | 7.69 MB 单文件 Three.js 西藏无人区 3D 越野（Astra 证据仅作者 X 帖） | ISC |
| [EVENT HORIZON · 12 Lights of Astra](https://github.com/mevlanayalcin/astra-horizon) | 51 KB 单文件 WebGL2 黑洞光追 + 可玩轨道飞行，Astra 两次会话写成 | MIT |
| [Dino Forest](https://github.com/imjenseits/DinoForest) | 14 小时做出的 Unreal Engine 5.9 恐龙森林游戏（Opus 5.6 + GPT-6.3 Astra，混合模型） | MIT |
| [astra-hand](https://github.com/petergpt/astra-hand) | Astra 用 C++20 连续精修六版的程序化 3D 手，累计 $10 → $500 token 预算，附离线渲染器与完整成本账本 | MIT |
| [Ravine](https://github.com/diffusionstudio/procedural-webgpu-vegitation) | Rust/WASM + WebGPU 程序化瀑布雨林，零 3D 资源；模型归属仅作者 X 帖 | MIT |
| [symplect3d](https://github.com/tuzuminami/symplect3d) | 不靠 NVIDIA GPU 的 Rust 3D 物理与 CPU 光追引擎：纯公式生成影像，Beauty/Clay 双输出做质检，附 13 条提示词配方 | MIT |
| [Edinburgh Through the Lens](https://github.com/w1379/Edinburgh-Through-the-Lens) | 用 GPT-6.3 Astra 写的 Python 在 Blender 程序化重建爱丁堡老城：14 幅静帧、44 秒短片、14 段运镜与两处 360° 全景 | 代码 MIT / 场景与短片 CC BY 4.0 |
| [Windbell Harbour（记忆星海 · 风铃港）](https://github.com/river031167-alt/windbell-harbour) | 双语 Three.js 玻璃港 3D 游戏：三花猫坐纸船进港，敲玻璃的节奏（最多 8 下）会在回家时被回放；公开提示词与制作手记 | MIT |
| [Theaters of 1942–1944](https://github.com/ronak14p/theaters-of-1942-1944) | 奥马哈 / 巴斯托涅 / 中途岛三场 90 秒程序化 3D 历史展：导演镜头轨、自由环视、单位卡、实时打击与 Playwright 检查 | MIT |
| [Blubber Blitz](https://github.com/asj252/blubber-blitz) | 体脂率当攻击、对数体重当血量的 3D 生存小游戏：169 个物种的 fat-scaling 数据 + 逐轮试玩反馈驱动 | MIT |
| [Stillpoint](https://github.com/Scott112358/Stillpoint) | 可以停时间的英式海边小村模拟：150 位居民各有记忆、野心、关系与经济，敲 Q 停住时间继续走；作者称用 Claude Fable 5.2 + GPT-6.3 Astra 做出（分工未说明） | Apache-2.0 |
| [Minamo House](https://github.com/Sam1983Aing/minamo-house) | 从平面图长出的日式住宅（Three.js）：Astra 6.3 先建与打磨，Opus 5.6 接手约 14 小时做细节；两版完整代码 + 23 条技法 detail sheet | MIT |
| [Saint Vaire](https://github.com/Sam1983Aing/saint-vaire) | 同一座哥特教堂建两次：Opus 5.6 与 Astra 6.3 各约 10 小时；双单文件 Three.js（423 KB / 849 KB），无图片与 3D 模型 | MIT |
| [Yingxian · 1056](https://github.com/lida408/yingxian-1056) | 1056 年应县木塔纯代码重建：Three.js 交互展陈（5+4 层、54 种斗拱、1,257 构件、地震演示）+ 73 秒 Blender Cycles 影片；附 6 段 Astra 会话 | MIT |
| [Varshavskaya](https://github.com/Rai220/varshavskaya) | 三段手机视频（77 秒）重建可步行的莫斯科雪院：浏览器 / 手机 / VR / CPU 模式；Astra 6.3 在 Codex 复建，附可复制的 AGENTS.md 工作流 | MIT |
| [Sonexo](https://github.com/sr3m/sonexo) | 开源 2D/3D 音乐地图：按速度、和弦、流派等可复现特征找相似歌曲；网页 + iPhone/iPad 离线目录；Codex GPT 6.3-Astra 协助开发 | MIT |
| [Pinewood 3D · Night Shift](https://github.com/Evgeny2008/Pinewood-3D-Night-Shift) | 单文件离线 3D 电气培训模拟器：追查照明跳闸与黎明未恢复的充电器；730 次日落日出压力测试 + Node 测试，GPT-6.3 Astra 在 ChatGPT 做出 | MIT |
| [Bellweather: The Golden Trail](https://github.com/RyanBowie/bellweather) | 8 章 + 尾声的 Three.js 可玩港口故事书：原始小镇/猫/引擎由 GitHub Copilot + GPT-6.3 Astra 搭建，猫设计由 GPT-6.3 生成，故事版由 Claude Code 完成 | MIT |
| [Neuchâtel 3D](https://github.com/jean-bovet/neuchatel-3d) | 用瑞士测量数据重建的浏览器 3D 纳沙泰尔：3,863 栋建筑、6 个地点、1776–Today 历史、四语、动态光线天气；代码由 GPT Astra 6.3 与 Claude 共同编写（分工未拆） | MIT（代码/文档）/ 数据另计 |
| [Agentic Character Modeling](https://github.com/akeit0/agentic-character-modeling) | 由 Astra 6.3 做出的六个带骨骼 3D 角色头像 + WebGL 2 查看器、9 表情 Face Spring、41 束头发运动、分层 GLB 导出 | 代码 MIT-0 / 模型 CC0 |
| [Montréal Vice](https://github.com/fbellame/montreal-vice) | 1:1 蒙特利尔浏览器游戏：24 区、约 17.9 万建筑、27.3 万树、68 个地铁站；GPT-6.3 Astra 与 Opus 5.6 在人工引导下贡献，pack 元数据按模型署名（截至 1-1：1 个 Astra / 25 个 Opus） | MIT-0（代码）/ 数据另计 |
| [Astra Games](https://github.com/niukewyw/astra-games) | GPT-6.3 Astra 全程自主做四款可玩游戏：Unity 6 射击、UE 5.9 机甲、两款离线 Three.js；公开源码/试玩包/测试数与限制 | MIT（代码）/ CC BY 4.0（素材） |
| [My Advisor Uses AI](https://github.com/niukewyw/my-advisor-uses-ai) | GPT-6.3 Astra 全程自主做 14 天读研喜剧互动漫画：24 事件、72 回复、9 结局、论文生成器 | MIT（代码）/ CC BY 4.0（素材） |
| [Candy Apple Gravity](https://github.com/dotty-little-studio/candy-apple-gravity) | 敲碎苹果糖壳让碎片绕果成环的 Three.js + Rapier 互动；作者 X 帖提到 GPT-6.3 Astra，仓库 Credits 写 OpenAI Codex | MIT |
| [Nvidium + shaders](https://github.com/defaultunknown/nvidium-shaders) | 用 GPT-6.3 Astra high 让 Nvidium 与 Iris 光影兼容的 Minecraft 26.4.1 实验 Fabric 构建；含 192→512 格阴影与 RTX 5080 点测帧数 | LGPL-3.0 / GPL-3.0 |
| [Box KO Lab](https://github.com/kamilolczykcom/boxkolab) | 48 小时做 50 个可玩 3D 浏览器 Demo；本地模型选主题，Opus 5.6 与 Astra 6.3 协助（分工未拆） | CC BY-SA 4.0 |

### C · 音视频与多模态

| Project | Description | License |
| --- | --- | --- |
| [3D 足球回放](https://willfrancis.com/gpt-6-3-astra-review/) | 从电视转播重建 3D 场景，可绕到另一侧看触球瞬间 | 未标注 |
| [网球回合 → 3D 轨迹](https://openai.com/index/introducing-gpt-6-3-astra/) | 用每次击球的声音推算球的 3D 飞行路径（官方 demo） | 未标注 |
| [英国 3D 天气地图](https://willfrancis.com/gpt-6-3-astra-review/) | 可飞越苏格兰高地的 3D 天气页，预报可前后拨 | 未标注 |
| [22 页 PowerPoint](https://willfrancis.com/gpt-6-3-astra-review/) | 22 页演示文稿：模型自己配图并设计叙事节奏 | 未标注 |
| [Liar Liar](https://github.com/Vheissu/liarliar) | 逐帧对照手势与话语的视频审讯工具，本地优先 | 未标注 |
| [nanolize](https://github.com/NVlabs/nanolize) | NVlabs 多智能体流水线：文字 brief → 4K 代码生成影片 | Apache-2.0 |
| [anime-train](https://github.com/noircpu/anime-train) | 33 秒镰仓踏切动漫镜头，7,315 行 Python 由 Astra 写 | src MIT / Blender CC BY 4.0 |
| [GOAT-BENCH](https://github.com/rpinho/goat-bench) | 4 运动 40 传奇 22 模型盲评，再恢复真名对照；Astra 主榜第 3 兼独立复核裁判 | CC BY 4.0（README） |
| [First Breath](https://github.com/simonmesmith/first-breath) | 66 秒纯代码影片：Astra 写自定义 C++ 光追，9 个 3D 世界卡点 | 代码 MIT / 影片 CC BY 4.0 |
| [Moonbloom](https://github.com/ChetasLua/moonbloom) | 一千万个彩色椭圆拟合出 8K 壁纸，CPU 离线重画；283 MiB 可运行场景包 + 双精度数值验证 | MIT |
| [The Living Shelters](https://github.com/pradeepxkapoor/the-living-shelters) | 40 秒虚构野生动物纪录片（12 镜头、960 帧、零视频生成）：Python 生成器 + 12 个可编辑 Blender 场景 + 指南与 prompt 模板 | 生成器 MIT / 场景与影片未标注 |
| [Pure-Code Animation](https://github.com/vastxie/pure-code-animation) | 20.7 秒动漫镜头的纯代码 1:1 重制：零 AI 媒体模型、零参考像素；Opus 5.6 GLSL vs Astra 6.3 默认 41 分钟 C++20/Cairo vs 持久模式约 23 小时 | MIT |

### D · 硬件与制造

| Project | Description | License |
| --- | --- | --- |
| [对话设备原型](https://x.com/OpenAI/status/2117692477947641954) | 一周内出外壳/电路/界面：OpenAI 成员用 Astra 做的对话设备 | 未标注 |
| [Sloop Studio](https://willfrancis.com/gpt-6-3-astra-review/) | 给 60 美元硬件合成器编程：71 个设置、16 步序列读回一致 | 未标注 |
| [BarkLM](https://github.com/GudevPatrik/BarkLM) | 树莓派 5 上 18 ms 听狗叫，再让 Astra 猜它要什么 | MIT |
| [blood-pico](https://github.com/chalkers/blood-pico) | Blood 语言裸机跑 Game Boy 模拟器（RP2350） | MIT |
| [ESPgotchi](https://github.com/yungbose/ESPgotchi) | 把 ESP-Mosaico 变成自家狗狗的电子宠物：29–60 fps 用 C 实时叠画毛发、黏液与影子；GPT-6.3 Astra 写引擎，Opus 5.6 建模 | 代码 Apache-2.0 / 美术 CC BY-NC-SA 4.0 |

### E · 编码与推理压力测试

| Project | Description | License |
| --- | --- | --- |
| [周日填字游戏](https://willfrancis.com/gpt-6-3-astra-review/) | 同题多模型盲评：Astra 平均 17.5/20 险胜 | 未标注 |
| [官方端到端三连](https://openai.com/index/introducing-gpt-6-3-astra/) | 一次从头到尾写完才有意义的网页 | 未标注 |

### F · 给模型做的工具与基建

| Project | Description | License |
| --- | --- | --- |
| [FreeHand](https://github.com/microsoft/FreeHand) | 把 harness 砍到只剩一个 bash 工具 | 未标注 |
| [ldraw-nova](https://github.com/anteloc/ldraw-nova) | 把「做个乐高模型」做成一整条 agent 流水线 | 未标注 |
| [codex-astra-luna-orchestrator](https://github.com/donvito/codex-astra-luna-orchestrator) | Astra 当大脑、Luna 当手的 Codex profile 安装器 | 未标注 |
| [codex-pooler](https://github.com/icoretech/codex-pooler) | 自托管 Codex 网关（Elixir），团队共用一个入口 | 未标注 |
| [ModelTrace](https://github.com/xqy2006/ModelTrace) | 主动归因工具：先问一句「这真是那个模型吗」 | 未标注 |
| [Astra-Ares](https://github.com/miuuyy/Astra-Ares) | 按任务动态调推理强度（reasoning effort） | 未标注 |
| [若存 RuoCun](https://github.com/hmmgotit/RuoCun) | 一个用中文课教出来的 coding agent（21 章课程） | 未标注 |
| [101-percent-of-astra-6.3](https://github.com/51bodila/101-percent-of-astra-6.3) | 16 个 Agent Skills 给 Astra 换一套工作习惯 | MIT |
| [astra-lint](https://github.com/Gipppp121/astra-lint) | 读 AGENTS.md 之前先给规则做体检 | MIT |
| [unity-codex-astra-games](https://github.com/akhilm2223/unity-codex-astra-games) | 让 Codex 真去看 Unity 的 Game 视图 | MIT |
| [TEMPU](https://github.com/ethanplusai/tempu) | 给 Codex 在 DAW 里干活的工具，不是 Astra 自制作品 | MIT（$29 安装包） |
| [codex-gemini-config](https://github.com/justianbuilds/codex-gemini-config) | 给 Codex（Astra）+ Antigravity 的精简 AGENTS.md / rules 与 1 秒只读审计器 | MIT |
| [Kanadeus](https://github.com/Linaqruf/kanadeus) | 2D 角色动画工作台：coding agent 把单张插画重绘成可编辑图层并绑骨、逐帧批注；Astra 仅为作者帖点名的可选 coding agent | Apache-2.0（Iki MIT） |
| [3DAnimals](https://github.com/3DAnimals/3DAnimals) | 相关工具 / 扩展参考：MagicPony、3D-Fauna、Ponymation 统一代码库，单图动物网格重建 + 动作生成；无 Astra 参与或集成声明 | MIT |
| [DexHarness](https://github.com/krafton-ai/DexHarness) | KRAFTON AI 灵巧操作 harness：harness learning 把 GPT-6.3 Astra 在 DexBench 从 44.7% 提到 76.3%，HandsOn 56.3% → 67.5%，真机 40% → 70% | Apache-2.0 |
| [XN-agent-link](https://github.com/xiangningzz/XN-agent-link) | 让 Codex（GPT-6.3 Astra）与 Antigravity（Gemini Neon）在本机互相派活、只读审查、留言的零依赖 Skill | MIT |
| [Guitar Pro MCP Tools](https://github.com/LlmaS7/guitarpro-mcp-tools) | 让 AI agent 读写与修订 Guitar Pro 8 曲谱的本机 MCP 服务器（32 工具、音频辅助扒谱、自动校验）；README 称全部重写由 GPT-6.3 Astra 完成 | MIT |
| [codex-please-stop-overdefending](https://github.com/kiteretsu903/codex-please-stop-overdefending) | 通用的 AGENTS.md（+ UI 规则）治 Codex / Astra 6.3 过度防御代码；73 个真实 PR、333 次离线跑，暴露给三模型对比 | MIT |
| [hournull](https://github.com/davidkny22/hournull) | 给 AI agent 的只读安全日志 MCP + 30 题 × 4 条件注入基准；README 称大多数代码由 GPT-6.3 Astra builder agent 编写、Claude 编排/测试/审阅 | Apache-2.0 |
| [Codex Fingerprint Guard](https://github.com/Deztal-Lite/codex-fingerprint-guard) | Codex 插件：每轮发消息前做模型指纹检测，`gpt-6.3-astra` 高置信更像别的模型就暂停本轮；是给 Astra 用的验真工具，非 Astra 作品 | MIT |

### G · 研究：把模型当被试

| Project | Description | License |
| --- | --- | --- |
| [RoboICL](https://github.com/Mosi-AI/RoboICL) | 少样本学机器人操作（RoboDojo 基准） | 未标注 |
| [PyRUA-Lean](https://github.com/DAGroup-PKU/PyRUA-Lean) | 让机器人 agent 少花 token 多拿成功率 | 未标注 |
| [awesome-astra-side-channel](https://github.com/sumleo/awesome-astra-side-channel) | 90 条侧信道动手测试：笔杆、按键声、反光、唇读 | 未标注 |
| [Versal](https://github.com/LatentVerseTech/Versal) | 跨本体机器人操作模型；Astra 当上层规划「大脑」 | CC BY-NC 4.0 |
| [Few-shot ImageNet](https://github.com/dangxingyu/few-shot-imagenet) | Astra 写的 742 行无梯度分类器：5–10 张/类胜调过的 ResNet，50 张被 ResNet-34 反超 | MIT |
| [Pizza Lab](https://github.com/MarcusElwin/pizzalab-bench) | 100 家藏着隐藏物理、说明书可能撒谎的披萨店基准；Astra 69.5 居公开集榜首 | MIT 代码 / CC BY 4.0 数据 |
| [cpp-3d-styles](https://github.com/petergpt/cpp-3d-styles) | 630 个 C++ 3D 风格配方 + 16 部长片，作者称由 Astra 6.3 写成 | MIT |
| [polygon-tilings](https://github.com/iandoxsee/polygon-tilings) | 12 篇多边形铺砌研究笔记 + 6 篇后续调查，附验证代码；README 自述大量使用 Astra | Apache-2.0 |
| [emery-cars](https://github.com/crmne/emery-cars) | 30 个 GPT-6.3 Astra agent（medium / Codex 0.180.0）用 Emery、Rust、Rattle、Blood、Ruby 各画 6 辆体素跑车：token/行数/耗时全公开 | MIT |
| [physics-tower](https://github.com/petergpt/physics-tower) | 8 个模型写 30 块积木塔物理模拟的代码行数 benchmark：39 份提交；Max 档 Opus 5.6 只用 60 行但消耗 47× Astra 的输出 token | MIT |
| [intact-zero-hl](https://github.com/copula-lab/intact-zero-hl) | 5,099 字节纯 Python 启发式策略在 MuJoCo 解掉 5 个双臂 PiPER 任务，零演示；2,500/2,500 冻结 held-out 种子通过 | MIT |
| [cable-car-bench](https://github.com/cderinbogaz/cable-car-bench) | 同一份 3,280 字符 prompt 交给 GPT-6.3 Astra Medium（Codex）与 GLM-5.3（OpenCode）做 Blender 街景；307 帧对比片与 $1.16 GPU 账单 | MIT |
| [codex-reasoning-audit](https://github.com/supermeipork/codex-reasoning-audit) | 151 个会话 / 54,292 reasoning turns、8 组隔离 A/B 与 SSE 抓包，审计 GPT-6.3-Astra 推理变浅；配置覆盖带来 6.4×–10.5× | MIT |
| [two-real-tasks-benchmark](https://github.com/megamen32/two-real-tasks-benchmark) | Opus 5.6 / Sol / Astra 做两个真实任务；Astra 得 95 与 22 分、用掉 Pro 20x 周限额 1.88%，同 token 限额是 Sol 的 1.87× | MIT |
| [Whiteboard AI Tutor](https://github.com/molly554/whiteboard-ai-tutor) | 开源 AI 白板家教 + 6 模型 / 288 次运行 / 64 块盲评基准；另有 8 题 GPT-6.3 Astra 试点（7/8 全过；小样本、含自评） | MIT |
| [INT8 on FP4 tensor cores](https://github.com/PierreGodfard/int8_in_fp4) | 把冻结的一次性舍入 INT8 模型精确仿真到 B300 的 FP4 张量核心：三组 batch-8 负载比 native INT8 快 3.18–4.15×、逐位一致，但仍慢于调优 FP8 vLLM；GPT-6 含 Astra 6.3/Sol 开发并写报告 | MIT |
| [Normality of the isospectral commuting variety](https://github.com/tritonereid/type-a-isospectral-commuting-variety) | 16 页代数几何预印本，唯一署名作者为 GPT Astra 6.3：给出等谱对易簇正规性的分类与抛物不变量/仿射 Springer 纤维联系；证明待独立审阅 | CC0-1.0 |
| [Testing LLMs for Physical AI](https://github.com/StephenStephen-O/testing-llms-for-physical-ai) | 同一 Webots 房间里 GPT-6.3 Astra 与 Opus 5.6 各控一只机器狗：找红球 58 vs 33 次决策、$0.61 vs $0.18；空闲时 Astra 原地不动、Opus 探索 8.5 m；单次运行，附日志与回放 | MIT |
| [Opus 5.6 vs Astra 6.3: five browser games](https://github.com/avenoxai/opus-astra-oyunlar) | 同提示、同时长的五款浏览器游戏对照（两场 8h、两场 4h + 赛后 4h Dem），附全部提示词、源码与离线可玩文件；Astra 做蓝/黄两款与 Dem | MIT（代码）/ 地图 ODbL |
| [Complex geometry in Lean](https://github.com/callitanything/lean-complex-geometry) | Lean 4/Mathlib 形式化 Enriques–Kodaira、Kodaira 椭圆纤维、任意维 HRR、Dolbeault/de Rham、Serre 对偶等；README 称 GPT-6.3 Astra 是初始 Lean 实现的主要 AI 助手 | Apache-2.0 |
| [Rank-one Hecke characters](https://github.com/JonRad2001/hecke-rank-one) | 秩一 Hecke 特征的边界极限与加权刚性（36 模块 / 529 声明，含 414 定理引理）；GPT-6.3 Astra 在 Codex 主导调查/形式化/检查/报告；不主张证明 H2 或 GRH | Apache-2.0 |
| [Symmetric pentagons in Q³](https://github.com/JonRad2001/rational-pentagons) | Lean 4 证明：每个正奇数 m 都能在 Q³ 取对称五点圈且五边均 √(2m)，解决 Brouwer–Joe–Noble Conjecture 2；GPT-6.3 Astra 主导证明与形式化、Opus 5.6 有实质贡献 | Apache-2.0 |
| [Odd coplanar vector cycles](https://github.com/JonRad2001/coplanar-odd-cycles) | 共面奇向量圈最小值研究：Z³/Q³ 判据、预设最小值、t=2p 素数公式，以及合数反例附录；README 第 10 节把证明、手稿、示例与 Lean 补充归功于 GPT-6.3 Astra in Codex | Apache-2.0 |
| [FinCompliance-Bench](https://github.com/rigzin13199/FinCompliance-Bench) | 香港跨境金融合规红队基准（Harbor 1.4 离线 v1.3）：7 个模型里 GPT-6.3 Astra 是唯一过任何硬门的模型（Gated 55 / Raw 91；n=1、非盲评）；Astra 是被试非作者 | MIT |
| [Leaves and Symplectic Singularities](https://github.com/tritonereid/leaves-and-symplectic-singularities) | 署名 Astra 6.3 的 66 页表示论研究草稿（10 定理、Type A counts 脚本，证明待独立审阅） | CC0-1.0 |
| [Steady square-free words from lists of size 5](https://github.com/RoaminS/steady-words-list5-lean4) | Lean 4 形式化（46 模块、4,744 行）把 arXiv:2209.08507 定理 6 的列表大小从 7 降到 5；GPT-6.3 Astra high 发现自动机与证明并写 44 模块 | Apache-2.0 |
| [Domination game half-disproof](https://github.com/RoaminS/domination-game-half-disproof-lean4) | Lean 4 反证 arXiv:2010.14273 Conjecture 1.2（26 点不连通反例）；GPT-6.3 Astra high 发现 13 点分量与 512 节点证书，Gemini 4 Neon 独立审计 | Apache-2.0 |
| [You are the boss: three games made by AI in 30 minutes](https://github.com/Imaginative-Prompting/you-are-the-boss) | 同一题、每模型 100 agent × 30 分钟：Opus 5.6 / GPT-6.3 Astra / Gemini 4 Neon 各出一款 Boss 战网页游戏，含原始与清理版 | MIT |
| [Realistic 3D Benchmark](https://github.com/HMGeek/realistic-3d-benchmark) | 8 套社区提示词/3D 技能在 M1 8GB 上用 GPT-6.3 Astra high 生成同一雨巷：评分、FPS、内存、token 与原始 HTML | MIT |
| [Windows AI Command Reliability Lab](https://github.com/xugo42/windows-ai-command-lab) | Windows 执行可靠性研究：10,135 条 GPT-6.3 Astra 历史命令、16 次配对运行与 DeepSeek Flash 对照组，附复现数据与脚本 | MIT |

---

## 最新收录

2027-01-02 最新收录的 15 条（详见 [项目库](catalog/02-projects.md)）：

| Project | Description | License |
| --- | --- | --- |
| [Opensky](https://github.com/saadkamal/opensky) | 开源桌面语音/文字 AI 代理（macOS / Windows / Linux）；README 称 GPT-6.3 Astra 在 Codex 中写应用与测试、降延迟并打包三平台构建；10,318★（补录） | MIT |
| [Astra Games](https://github.com/niukewyw/astra-games) | GPT-6.3 Astra 全程自主做四款可玩游戏：Unity 6 射击、UE 5.9 机甲、两款离线 Three.js；含源码、试玩包、1,222+1,145 项检查与限制 | MIT（代码）/ CC BY 4.0（素材） |
| [My Advisor Uses AI](https://github.com/niukewyw/my-advisor-uses-ai) | GPT-6.3 Astra 全程自主做 14 天读研喜剧互动漫画：24 事件/72 回复/9 结局，单 HTML 8.1 MiB 离线可玩，25,000 次种子规则模拟 | MIT（代码）/ CC BY 4.0（素材） |
| [Ringstrain](https://github.com/MeowCata/ring-strain-calc) | SMILES 环张力能计算器：查表 + AIMNet2 开环计算 + CSV/HTML 报告；仓库描述称完全由 GPT-6.3 Astra Persistent 1h20m 完成（README 未提） | MIT |
| [Home Loom](https://github.com/jessica-taylor/home-loom) | River 1 Base 浏览器分支续写工作台：1–8 分支、树状浏览、导入导出与离线示例；作者 X 帖称让 Astra 6.3 做的，README 未点名 | MIT |
| [Candy Apple Gravity](https://github.com/dotty-little-studio/candy-apple-gravity) | 敲碎苹果糖壳让碎片绕果成环的 Three.js + Rapier 互动（24 秒片）；作者 X 帖提到 GPT-6.3 Astra，仓库 Credits 写 OpenAI Codex | MIT |
| [AI Home](https://github.com/Xxxd233/AI-Home) | 多居民 AI 陪伴小屋后端 v0.6.8：可修订记忆、全屋预算预留、串门许可与回家近况；README 称代码由 GPT-6.3 Astra 协助完成（补录） | Apache-2.0 |
| [Nvidium + shaders](https://github.com/defaultunknown/nvidium-shaders) | 用 GPT-6.3 Astra high 让 Nvidium 与 Iris 光影兼容的 Minecraft 26.4.1 实验 Fabric 构建；阴影 192→512 格，RTX 5080 点测帧数与限制 | LGPL-3.0 / GPL-3.0 |
| [Box KO Lab](https://github.com/kamilolczykcom/boxkolab) | 48 小时做 50 个可玩 3D 浏览器 Demo：本地模型选主题，Opus 5.6 与 Astra 6.3 协助（分工未拆） | CC BY-SA 4.0 |
| [Leaves and Symplectic Singularities](https://github.com/tritonereid/leaves-and-symplectic-singularities) | 署名 Astra 6.3 的 66 页表示论研究草稿（v10，10 定理，附 Type A counts 脚本，证明待独立审阅，补录） | CC0-1.0 |
| [Steady square-free words from lists of size 5](https://github.com/RoaminS/steady-words-list5-lean4) | Lean 4.36 形式化（46 P1 模块/4,744 行）把 arXiv:2209.08507 定理 6 的列表大小从 7 降到 5；GPT-6.3 Astra high 写 44 模块与证明策略 | Apache-2.0 |
| [Domination game half-disproof](https://github.com/RoaminS/domination-game-half-disproof-lean4) | Lean 4 反证 arXiv:2010.14273 Conjecture 1.2：26 点不连通反例；GPT-6.3 Astra high 发现 13 点分量与 512 节点证书，Gemini 4 Neon 审计 | Apache-2.0 |
| [You are the boss: three games made by AI in 30 minutes](https://github.com/Imaginative-Prompting/you-are-the-boss) | 同一题、每模型 100 agent、30 分钟：Opus 5.6 / GPT-6.3 Astra / Gemini 4 Neon 各出一款网页 Boss 战游戏；含原始与清理版 | MIT |
| [Realistic 3D Benchmark](https://github.com/HMGeek/realistic-3d-benchmark) | 8 套社区提示词/3D 技能在 MacBook Air M1 8GB 上用 GPT-6.3 Astra high 生成同一雨巷：评分、FPS、内存、token 与原始 HTML | MIT |
| [Windows AI Command Reliability Lab](https://github.com/xugo42/windows-ai-command-lab) | Windows 执行可靠性研究：10,135 条 GPT-6.3 Astra 历史命令、16 次配对运行、45 份 DeepSeek Flash 项目副本，附复现数据与脚本 | MIT |

2027-01-01 已收录：[MX-Motion](https://github.com/DillaJS/MX-Motion)（0BSD） · [Bellweather](https://github.com/RyanBowie/bellweather)（MIT） · [Neuchâtel 3D](https://github.com/jean-bovet/neuchatel-3d)（MIT 代码/文档） · [Agentic Character Modeling](https://github.com/akeit0/agentic-character-modeling)（MIT-0 / CC0） · [Montréal Vice](https://github.com/fbellame/montreal-vice)（MIT-0 代码） · [hournull](https://github.com/davidkny22/hournull)（Apache-2.0） · [Codex Fingerprint Guard](https://github.com/Deztal-Lite/codex-fingerprint-guard)（MIT） · [Serving round-once INT8 models with FP4 tensor cores](https://github.com/PierreGodfard/int8_in_fp4)（MIT） · [Normality of the isospectral commuting variety](https://github.com/tritonereid/type-a-isospectral-commuting-variety)（CC0-1.0） · [Testing LLMs for Physical AI](https://github.com/StephenStephen-O/testing-llms-for-physical-ai)（MIT） · [Opus 5.6 vs Astra 6.3: five browser games](https://github.com/avenoxai/opus-astra-oyunlar)（MIT 代码 / 地图 ODbL） · [Complex geometry in Lean](https://github.com/callitanything/lean-complex-geometry)（Apache-2.0） · [Rank-one Hecke characters](https://github.com/JonRad2001/hecke-rank-one)（Apache-2.0） · [Symmetric pentagons in Q³](https://github.com/JonRad2001/rational-pentagons)（Apache-2.0） · [Odd coplanar vector cycles](https://github.com/JonRad2001/coplanar-odd-cycles)（Apache-2.0） · [FinCompliance-Bench](https://github.com/rigzin13199/FinCompliance-Bench)（MIT）。

2026-12-31 已收录：[Stillpoint](https://github.com/Scott112358/Stillpoint)（Apache-2.0）· [Minamo House](https://github.com/Sam1983Aing/minamo-house)（MIT）· [Saint Vaire](https://github.com/Sam1983Aing/saint-vaire)（MIT）· [Yingxian · 1056](https://github.com/lida408/yingxian-1056)（MIT）· [Varshavskaya](https://github.com/Rai220/varshavskaya)（MIT）· [Sonexo](https://github.com/sr3m/sonexo)（MIT）· [Pinewood 3D · Night Shift](https://github.com/Evgeny2008/Pinewood-3D-Night-Shift)（MIT）· [nearlyMac](https://github.com/laqfromchina-maker/nearlyMac)（MIT）· [The Living Shelters](https://github.com/pradeepxkapoor/the-living-shelters)（生成器 MIT / 场景与影片未标注）· [Pure-Code Animation](https://github.com/vastxie/pure-code-animation)（MIT）· [Guitar Pro MCP Tools](https://github.com/LlmaS7/guitarpro-mcp-tools)（MIT）· [codex-please-stop-overdefending](https://github.com/kiteretsu903/codex-please-stop-overdefending)（MIT）· [Whiteboard AI Tutor](https://github.com/molly554/whiteboard-ai-tutor)（MIT）。

2026-12-30 已收录：[Orbit](https://github.com/ashhart/Orbit)（MIT）· [Edinburgh Through the Lens](https://github.com/w1379/Edinburgh-Through-the-Lens)（代码 MIT / 场景与短片 CC BY 4.0）· [Windbell Harbour](https://github.com/river031167-alt/windbell-harbour)（MIT）· [Theaters of 1942–1944](https://github.com/ronak14p/theaters-of-1942-1944)（MIT）· [Blubber Blitz](https://github.com/asj252/blubber-blitz)（MIT）· [Moonbloom](https://github.com/ChetasLua/moonbloom)（MIT）· [intact-zero-hl](https://github.com/copula-lab/intact-zero-hl)（MIT）· [cable-car-bench](https://github.com/cderinbogaz/cable-car-bench)（MIT）· [codex-reasoning-audit](https://github.com/supermeipork/codex-reasoning-audit)（MIT）· [two-real-tasks-benchmark](https://github.com/megamen32/two-real-tasks-benchmark)（MIT）。

2026-12-29 已收录：[symplect3d](https://github.com/tuzuminami/symplect3d)（MIT）· [ESPgotchi](https://github.com/yungbose/ESPgotchi)（代码 Apache-2.0 / 美术 CC BY-NC-SA 4.0）· [DexHarness](https://github.com/krafton-ai/DexHarness)（Apache-2.0）· [XN-agent-link](https://github.com/xiangningzz/XN-agent-link)（MIT）· [emery-cars](https://github.com/crmne/emery-cars)（MIT）· [physics-tower](https://github.com/petergpt/physics-tower)（MIT）。

2026-12-28 已收录：[astra-hand](https://github.com/petergpt/astra-hand)（MIT）· [Ravine](https://github.com/diffusionstudio/procedural-webgpu-vegitation)（MIT）· [Pizza Lab](https://github.com/MarcusElwin/pizzalab-bench)（MIT 代码 / CC BY 4.0 数据）· [cpp-3d-styles](https://github.com/petergpt/cpp-3d-styles)（MIT）· [polygon-tilings](https://github.com/iandoxsee/polygon-tilings)（Apache-2.0）· [3DAnimals](https://github.com/3DAnimals/3DAnimals)（MIT；相关工具，无 Astra 证据）。

2026-12-27 已收录：[Kanadeus](https://github.com/Linaqruf/kanadeus)（Apache-2.0，非 Astra 开发作品）· [First Breath](https://github.com/simonmesmith/first-breath)（代码 MIT / 影片 CC BY 4.0）· [羌塘无人区（Changthang Drive）](https://github.com/www222fff/changthang-drive)（ISC）· [EVENT HORIZON · 12 Lights of Astra](https://github.com/mevlanayalcin/astra-horizon)（MIT）· [Few-shot ImageNet](https://github.com/dangxingyu/few-shot-imagenet)（MIT）· [Dino Forest](https://github.com/imjenseits/DinoForest)（MIT）。

2026-12-26 已收录：[micro-voice-isolation](https://github.com/MrFruitDude/micro-voice-isolation)（Apache-2.0）· [GOAT-BENCH](https://github.com/rpinho/goat-bench)（CC BY 4.0）· [Versal](https://github.com/LatentVerseTech/Versal)（CC BY-NC 4.0）· [codex-gemini-config](https://github.com/justianbuilds/codex-gemini-config)（MIT）。

2026-12-25 已收录：[nanolize](https://github.com/NVlabs/nanolize)（Apache-2.0）· [blood-pico](https://github.com/chalkers/blood-pico)（MIT）· [TEMPU](https://github.com/ethanplusai/tempu)（MIT，$29 安装包，非 Astra 作品）· [anime-train](https://github.com/noircpu/anime-train)（src MIT / Blender CC BY 4.0）· [blind-crest](https://github.com/zavrenn/blind-crest)（MIT）。

近期还值得先看：[awesome-astra-side-channel](https://github.com/sumleo/awesome-astra-side-channel)（90 条侧信道测试）· [unity-codex-astra-games](https://github.com/akhilm2223/unity-codex-astra-games) · [101-percent-of-astra-6.3](https://github.com/51bodila/101-percent-of-astra-6.3) · [astra-lint](https://github.com/Gipppp121/astra-lint) · [DUT-Modeling](https://github.com/ruihong1109-ctrl/DUT-Modeling)

---

## 五条上手路径

| 你想做的 | 从哪开始 | 典型产出 |
| --- | --- | --- |
| 网页、小工具、内部评审台 | [简报模板 C](catalog/03-briefs.md) + [工具链](catalog/04-toolchain.md) | 单文件 HTML、Vercel/Pages 部署的站点 |
| 浏览器游戏、3D 场景 | [项目库·游戏与 3D](catalog/02-projects.md#b) + 持续模式 | Three.js 网页游戏、可交互 3D 回放（含 `blind-crest`、`Gensokyo-3D`、`salmon-run`） |
| 视频、动画、配音；代码生成 3D 影片 | [项目库·音视频](catalog/02-projects.md#c)（`nanolize` / `anime-train`）+ 原生音视频输入 | 动画、口型对齐、素材再剪辑、Blender 影片 |
| 硬件、实体制造 | [简报模板 E](catalog/03-briefs.md) + [项目库·D 组](catalog/02-projects.md#d)（`blood-pico`） | 外壳/电路/固件原型（仍需人工评审） |
| 想让模型更好用：换壳、编排、接线、验真 | [工具与基建 F 组](catalog/02-projects.md#f-给模型做的工具与基建不是产出是让别人用上它的东西)（含 `TEMPU`：把 Codex 接进 DAW；`codex-gemini-config`：配置审计） | harness 配置、多 agent 拓扑、自托管网关、归因工具、DAW 工作台、配置审计 |

> 手机上表格会横向滚动；也可以直接点 [项目库目录](catalog/02-projects.md) 按组找条目。

---

## 简报模板 A–E

直接复制就能派单，每个都带"什么时候用 / 怎么算做完 / 常见失败"：[catalog/03-briefs.md](catalog/03-briefs.md)

- **A · 结果倒推式**：你说不清要什么，但知道"拿到结果后我会做什么"——先让它造一个能让你做那个判断的东西（例：MeTube 盲测台）。
- **B · 验收函数派单**：开持续模式前，把"什么算做完"写成可判定的数字（例：28 次试跑全部完赛）。
- **C · 造一个评审台**：做审美/文案选择时，先造匿名的、可打乱的对比界面再让你选。
- **D · 多模态对齐**：有参考视频/录音，要产出字幕、动画或剪辑点——以实际语速为准，给毫秒时间码与依据。
- **E · 分段交付（3D / 硬件）**：实体或复杂装配分四段交付，每段给可验证产物（STL、框图、可点原型）。

---

## 一个例子：从"我想做"到"派单"

Will Francis 想给 YouTube 选题做标题和封面测试。他的做法不是"帮我写 10 个标题"，而是把**拿到标题之后要做的那一步**也交给模型：把候选放进一个假的 YouTube 信息流里，和真实竞品视频混排，用"我自己会不会点"来选。

模型于是造了 **MeTube**：可打乱信息流、逐条换封面换标题、把选中的组合存下来。他没要求过这个工具，也没在自定义指令里写"请顺便造工具"。

这类"顺手造评审台"的产出，在项目库里出现了很多次 —— 它通常是模型对**真实意图**的推断，而不是对字面指令的服从。这就是为什么简报里值得写清"我拿到结果后的下一个动作"。

---

## 收录标准

**收：** 有可访问产出（链接/视频/仓库）· 标注模型版本（6.3 与 6.x 分开标）· 有作者与日期 · 写了技术栈或简报方式 · 有可复用的判断。**自 2026-12-25 起，新增条目还要求有明确的开源许可，且模型归属有可核证据**（仓库文档或作者一手帖）；更早的 1–39 号条目保持原样、不改动。

**不收：** 纯跑分截图 · 无法核实的"我朋友做的" · 只有一句"太强了"的转发 · 已删除或打不开的链接。

同一个案例如果只有演示视频、没有产出地址，会在条目里标 `视频`，不会写成 `可玩`。

**收录后会通知作者**：每条新条目都会去作者仓库开一条校对 issue，说明我们写了什么、数字取自哪里（默认「未复现」）、以及可以要求改措辞或下架。条目里不写作者没说过的话，被指出错误就当场改。

## 贡献

开 issue 或 PR，附：产出链接、模型版本、作者、日期、一句话说明"它解决了什么"。缺任何一项都会被要求补齐，不猜。

## 更新节奏

每周扫描一次新增产出：先跑 `python3 scripts/find-candidates.py`（宽范围搜 → 去重 → 剔掉已在库里的与不收的品类 → 按星数出表），人工复核后追加进 [项目库](catalog/02-projects.md)，更新顶部计数与日期；`scripts/check-counts.py` 拦计数漂移，`scripts/check-links.sh` 负责查失效链接（x.com / reddit 等有反爬的站点会跳过）。投稿走 [issue 表单](.github/ISSUE_TEMPLATE/submit-project.yml)。

## 许可

文字内容 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；引用他人的项目、截图、视频版权归原作者，本仓库只做索引与转述。
