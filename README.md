# Astra Lab

**GPT-6.3 Astra 创作与制造索引** — 中文优先，条目双语。
**An index of things people built with GPT‑6.3 Astra** — reusable briefs, toolchains and acceptance checks.

> 更新：2026-12-20 · 39 条（24 个案例 + 10 个工具与基建 + 5 条研究与测试）· 5 个简报模板 · 每条都带来源
> Updated 2026-12-20 · 39 entries (24 builds + 10 tools and infrastructure + 5 research and tests) · 5 brief templates · every entry sourced

模型于 **2026-12-11** 发布，在 ChatGPT、Codex 和 API 上线（模型名 `gpt-6.3-astra`）。这个仓库不追新闻，只收集**能被再次派活的样本**：别人做成了什么、用了什么栈、简报怎么写的、怎么判断做完了。

The model shipped on **2026-12-11** — see [OpenAI's announcement](https://openai.com/index/introducing-gpt-6-3-astra/). This repo collects samples you can hand to the model again: what was built, with what stack, briefed how, and how "done" was judged.

---

> 给 agent 读的版本：[`llms.txt`](llms.txt) — 全部 39 条压成一页，含分组、文件说明与引用规则。
> For agents: [`llms.txt`](llms.txt) flattens all 39 entries into one page with grouping, files and citation rules.

## 先看结论 · Five findings

1. **这一代真正的增量是"它自己会验收"。** 持续模式（Persistent mode）下它能对同一个目标跑几小时，自己试玩关卡、反复渲染调光、跑测试再改，不用你一句句催。目标写得越像验收函数，收益越大。
2. **音视频成了原生输入。** 不用先转写成文字：能从语气变化、两人同时说话里抓信息，也能逐帧跟动作、把听到的和看到的对上。配音对齐、转播画面复原这类活因此变得可行。
3. **网页与视觉设计的提升最直观。** 官方用 855 份网页简报做盲测，评审约 **4/5** 的情况选了新模型的设计；社区一致的体感是"vibe-coded 味"明显变少。
4. **上限取决于你给不给验收标准。** 只给"做个游戏"，你会得到一个 demo；给出"28 次试跑都要完赛""71 个参数与 16 步序列要读回一致"，它才会自己往那个标准上收敛。
5. **额度是真实约束。** Plus/Pro/Business 用量是上一代的 **3 倍**，API 两种模式都快 **25%**、单价不变；但社区实测重度使用一上午就能把 5 小时池打到 0%。持续模式尤其费 token。

---

## 四条上手路径 · Four ways in

| 你想做的 | 从哪开始 | 典型产出 |
| --- | --- | --- |
| 网页、小工具、内部评审台 | [简报模板 C](catalog/03-briefs.md) + [工具链](catalog/04-toolchain.md) | 单文件 HTML、Vercel/Pages 部署的站点 |
| 浏览器游戏、3D 场景 | [项目库·游戏与 3D](catalog/02-projects.md) + 持续模式 | Three.js 网页游戏、可交互 3D 回放 |
| 视频、动画、配音 | [项目库·音视频](catalog/02-projects.md) + 原生音视频输入 | 动画、口型对齐、素材再剪辑 |
| 硬件、实体制造 | [简报模板 E](catalog/03-briefs.md) | 外壳/电路/固件原型（仍需人工评审） |
| 想让模型更好用：换壳、编排、接线、验真 | [工具与基建 F 组](catalog/02-projects.md#f-给模型做的工具与基建不是产出是让别人用上它的东西) | harness 配置、多 agent 拓扑、自托管网关、归因工具 |

---

## 目录 · Contents

- [01 · 官方能力速查](catalog/01-official.md) — 发布信息、能力边界、持续模式怎么开
- [02 · 项目库](catalog/02-projects.md) — 39 条：24 个案例 + 10 个工具与基建 + 5 条研究与测试，按"网页/游戏/音视频/3D/硬件/基建/研究"分组
- [03 · 简报模板](catalog/03-briefs.md) — 5 个可直接复制的派单写法，附验收标准
- [04 · 工具链](catalog/04-toolchain.md) — Codex、MCP、常用栈与部署
- [05 · 额度与成本](catalog/05-cost.md) — 套餐、实测账本、什么时候会烧空
- [来源清单](sources.md) — 全部 URL、日期、证据等级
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

每周扫描一次新增产出：先跑 `python3 scripts/find-candidates.py`（宽范围搜 → 去重 → 剔掉已在库里的与不收的品类 → 按星数出表），人工复核后追加进 [项目库](catalog/02-projects.md)，更新顶部计数与日期；`scripts/check-links.sh` 负责查失效链接（x.com / reddit 等有反爬的站点会跳过）。投稿走 [issue 表单](.github/ISSUE_TEMPLATE/submit-project.yml)。

## 许可 · License

文字内容 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；引用他人的项目、截图、视频版权归原作者，本仓库只做索引与转述。
