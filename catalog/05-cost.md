# 05 · 额度与成本

数字分两类：**官方说法**、**社区实测**。两类都标来源，别混着引用。

## 官方

| 项 | 内容 | 来源 |
| --- | --- | --- |
| 套餐覆盖 | Plus、Pro、Business、Edu、Enterprise | [官方文档](https://learn.chatgpt.com/docs/whats-new/gpt-63-astra) |
| 用量 | Plus / Pro / Business 为上一代的 **3 倍** | [OpenAI 公告](https://x.com/OpenAI/status/2131466959531442389) |
| API 速度 | standard 与 fast 都提升 **25%** | Will Francis 转述官方 |
| API 单价 | 每 token 标准价不变 | 同上 |
| 持续模式 | 单请求最长 24 小时（API beta）；"会显著多消耗 token" | 官方文档 |

## 社区实测

**Plus 一上午打空 5 小时池** — Jiao669，2026-12-12
真实项目在 Codex 里跑，早上到中午把 5 小时池打到 0%。翻 3 倍不等于能当主力。
<https://x.com/Jiao669/status/2131601705158459822>

**6.3 vs Claude Opus 5.6（预发布期对照）** — andreysuperior，2026-12-06
同一参考、同一任务，做直升机模型：

| 模型 | 耗时 | 花费 |
| --- | --- | --- |
| GPT-6.3 Astra | 60 分钟 | $4.20 |
| Opus 5.6 | 66 分钟 | $9.80 |

<https://x.com/andreysuperior/status/2129701397130358853>

**持续模式的收益（社区测）** — NFT_Chen，2026-12-11
开持续模式后自测：高难数学 67.3% → 78.5%，内核编写 60.8% → 76.5%。口径未公开，当参考不当定论。
<https://x.com/NFT_Chen/status/2131471017881239907>

**综合评分 4.5/5** — Will Francis，2026-12-11
他的用法是 ChatGPT 与 Claude 分摊任务（"同一批文件夹，两边都开"），主要就是为了绕额度。
<https://willfrancis.com/gpt-6-3-astra-review/>

**一部 40 秒 4K 单镜的账：515 个 agent 会话 · 6,281 M token · $4,518.60 · 33 小时** — NVlabs/nanolize，2026-12-25
`README` 表给的是作者自报的整片数字（模型费按历史价、不含 GPU 费；GPU 工时 731.30 含等待与分配，`RESULTS.md` 另给渲染 91.33 GPU 小时）。这是**混合模型 harness**（Astra 只是部分席位，见 [项目库 40 号](02-projects.md#40-nano-code2video--nanolize--用公开模型复现gpt-ada-同款4k-代码视频--63)），且有人工纠正与重跑；读的时候把"人做的部分"也算进成本。
<https://github.com/NVlabs/nanolize> · <https://x.com/yukangchen_/status/2136144236978610311>

## 怎么省

1. **方向用小样验证**：同一目标先用普通模式跑 10 分钟，确认路子对，再开 ∞。
2. **验收写死**：没验收标准的持续模式 = 用 token 换随机数。
3. **按任务分模型**：文案/结构用便宜的，视觉与 3D 再上 6.3。
4. **API 比订阅可控**：批量任务走 API，按 token 记账，不会突然撞 5 小时池。
5. **本地先跑**：构建、测试都在本地，别让模型在部署环境里反复试错。
