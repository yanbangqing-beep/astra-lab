# 03 · 简报模板

五个可直接复制的派单写法（A–E 编号与数量不变）。每个都写明：什么时候用、模板、怎么算做完、常见失败。
中文模板可直接用；英文版在每节末尾给一句对应写法（`EN:`）。想先看现成的产出，回 [02 · 项目库](02-projects.md) 或 [README · Five ways in](../README.md#five-ways-in)。

---

## A. 结果倒推式 · Brief from the next action

**什么时候用：** 你说不清要什么，但知道"拿到结果后我会做什么"。

**为什么有效：** 项目库里最好的几个产出（MeTube、配音台）都不是被要求的，而是模型推断出下一步后顺手造的。你把下一步写清楚，等于把这次推断变成必然。

```text
我要做的是：<最终要决定的事，例如「下周发哪条视频」>
现在卡在：<具体判断，例如「三个标题里选一个，但我不知道封面配哪个」
所以我要看的是：<希望的对比形态，例如「同一封面配三个标题，和竞品混排，我按会不会点来选」>
我拿到这个对比之后会：<下一个动作，例如「把选中的组合存下来，直接去拍」

不要先写文章/给建议。先造一个能让我做这个判断的东西，跑给我看。
如果为了让我判断需要额外数据，自己找，并标出来源。
```

**验收：** 你能在一个界面上完成那个判断，且选择结果被保存/可复现。
**常见失败：** 模型直接给"10 个标题 + 分析"，没有对比环境——这时回一句"把候选放进可比较的环境里"。

EN: *I need to decide X. The blocker is Y. Show me a comparison that lets me judge by Z. Build the judging surface first, not the write-up.*

---

## B. 验收函数派单 · Brief with an acceptance function

**什么时候用：** 开持续模式（∞），要它自己跑几小时。

**核心：** 给一个**可判定的完成条件**，而不是"做好一点"。项目库里两个最强的自测案例（帆船挪浮标、71 参数读回一致）都靠这个。

```text
目标：<一句话，例如「浏览器里可玩的 3D 帆船，过完 3 个浮标算完成一轮」>

验收标准（必须自己验证，不通过就继续改）：
1. 自动跑 30 轮，全部完赛；任何一轮卡住超过 20 秒视为失败
2. 第三段的舵量误差不得导致顶风停滞
3. 帧率在 60fps 上下，移动端降级后不低于 30fps
4. 不引入需要登录的服务；构建产物可直接打开

做法自由：改赛道、改船、改操作都行。每轮改完说明改了什么、指标怎么变。
全部通过后，给我一份「改了什么」的清单和最终链接。
```

**验收：** 它自己给出跑测记录 + 指标前后对比，而不是"我改好了"。
**常见失败：** 验收条件本身不可测（"看起来自然"）——改成可测代理（帧率、完赛率、参数一致数）。
**成本提醒：** 持续模式会显著多花 token，先跑 1 轮确认方向再放开。

EN: *Goal + numbered acceptance checks it must verify itself. It may change anything, but must report what changed and how metrics moved.*

---

## C. 造一个评审台 · Build a judging surface

**什么时候用：** 需要做审美/文案选择，模型和你的品味都可能偏。

```text
我在选 <N 个候选>：<贴候选>
问题是我看单个都还行，看不出哪个更好。

请造一个能盲测的界面：
- 候选与 <真实竞品/参照物> 混排，每次随机顺序
- 可以单独换其中一个元素（标题/封面/配色）看组合效果
- 可以标记「我会选这个」，把选择存下来，最后给我一张选择记录
- 不要显示哪个是 AI 生成的

做完给我链接和一句话操作说明。
```

**验收：** 你能在不知道来源的情况下做出选择，且记录可回看。
**常见失败：** 界面把候选标成"方案 A/B/C"——要求打乱并匿名。

EN: *Build a blind-test UI that mixes my candidates with real references, shuffles, allows swapping one element at a time, and records my picks.*

参考案例：MeTube（[项目库 1 号](02-projects.md#1-metube--youtube-选题盲测台--63)）；判分台类工具见 [项目库 A 组](02-projects.md#a)。

---

## D. 多模态对齐 · Align against audio/video

**什么时候用：** 有参考视频/录音，要产出对齐的字幕、动画、剪辑点。

```text
附件是 <参考视频/录音>。我要产出 <字幕/动画/剪辑清单>。

要求：
1. 以「听到的实际语速」为准，不要按预设时长切
2. 每个对齐点给出时间码（毫秒），并说明你依据的是哪段声音或画面
3. 画面里有快速动作的地方，回到那几秒用更高帧率看，再给结论
4. 不确定的对齐点单独列表，不要猜
```

**验收：** 每个时间码都能在参考里对上；不确定项被显式列出。
**常见失败：** 模型按转写稿平均分配时长——明确要求"以实际语速为准"。

EN: *Align to the actual pacing in the recording; give millisecond timecodes with the evidence you used; flag uncertain ones instead of guessing.*

参考案例：配音工作台（[项目库 3 号](02-projects.md#3-配音工作台--先录人声动画回头对齐--63)）、Liar Liar（[34 号](02-projects.md#34-liar-liar--逐帧对手势和嘴上说的对不上--63)）；代码生成影片的流水线见 [40 号 nanolize](02-projects.md#40-nano-code2video--nanolize--用公开模型复现gpt-ada-同款4k-代码视频--63)。

---

## E. 分段交付（3D / 硬件） · Staged delivery

**什么时候用：** 实体或复杂装配，一次要全量必然崩。

```text
目标：<例如「一台能对话的桌面设备原型」>
分四段交付，每段给我可验证的东西，不要跳段：

1. 方案与约束：3 个形态方案 + 每个的体积/散热/成本约束
2. 外壳：可打印的模型（给 STL）+ 装配说明 + 干涉检查结果
3. 电路：板级框图 + 关键器件选型 + 供电预算
4. 交互：界面流程 + 状态机 + 一个可点的原型

每段结束时列出「还不确定的事」，等我确认再进下一段。
```

**验收：** 每段有可交付物（STL、框图、可点原型）和明确的未决项。
**常见失败：** 模型一口气给"完整方案"但没有可制造细节——要求分段的实物级产物。

EN: *Deliver in four gated stages — concept/constraints, enclosure (STL + interference check), electronics (block diagram + BOM), interaction (clickable prototype). List open questions at each gate.*

---

## 通用三条

1. **写"不要什么"比写"要什么"省事**：不要登录、不要后端、不要新依赖。
2. **要求它自报证据**：跑了几轮、指标多少、哪一步是猜的。
3. **让它先证明方向再展开**：先给最小可判定版本，通过再谈美化。
