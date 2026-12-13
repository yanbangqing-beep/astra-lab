# 02 · 项目库

18 个案例，按"产出形态"分组。每条都给：做了什么、用了什么、链接、来源。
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

## 从这 18 个里能抽出的规律

1. **验收标准比提示词长**：能自己收敛的案例，都在简报里带了可判定的完成条件（完赛、参数一致、点击率盲测）。
2. **"顺手造工具"是高频模式**：MeTube、配音台、评审台都是模型推断意图后的产物——所以要敢把"下一步"写进简报。
3. **外部生成器靠 MCP 接**：3D 资产、素材、数据源，走 MCP 比让模型手搓更稳。
4. **部署即成品**：Vercel / Pages / chatgpt.site 让"一句话到可访问"闭环，交付物是链接，不是截图。
5. **中文社区偏互动玩具**（织物、赛车），英文社区偏工作流工具（评审台、下载器、编排器）——两边互补。
