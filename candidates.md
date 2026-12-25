# 内部候选清单 · Internal candidates（未收录，仅内部记录）

**仅内部记录，不计入 [项目库](catalog/02-projects.md) 的 44 条统计，也不进 README「最新开源项目」列表。**

收录原则：**只收有明确开源授权的项目**；模型归属要有可核的证据（仓库文档或作者一手帖）。下面这些在 2026-12-25 的扫描里看过、但按原则暂不列入正式条目，留档备查。

| # | 项目 | 仓库 / 许可 | 为什么未收录 | 何时可再议 |
| --- | --- | --- | --- | --- |
| 41 | astra-3d-studio — 给编程 agent 的"3D 工作室"：一句话需求 → Three.js / Blender / Unreal 镜头 | [0xCodez/astra-3d-studio](https://github.com/0xCodez/astra-3d-studio)（★228，2026-12-25 时点）· **无 LICENSE 文件**（GitHub license: null） | **无 LICENSE 文件，未收录**；取得授权后可复核再收。README 角色表写 Astra 是 lead modeller、`studio/astra-task.md` 写 "Use GPT-6.3 Astra Persistent … for all modelling"，但同时 `studio/atlas/CREDITS.md` 写明是混合团队（Opus 5.5 早期 Atlas、Opus 5.6 修订几何、Fable 5.2 评审）——即使将来收了，也要标"混合团队，非全 Astra" | 作者补 LICENSE（或书面授权） |
| 42 | 3D-Studio-Astra-6.3 — 让 Blender 镜头变成"灰模→线框→材质→成片"的分解动画 | [DipperPol/3D-Studio-Astra-6.3](https://github.com/DipperPol/3D-Studio-Astra-6.3)（★4，2026-12-25 时点）· **无 LICENSE 文件** | **无 LICENSE 文件，未收录**；取得授权后可复核再收。README workflow 图 alt 写 "GPT-6.3 Astra in T3 Code plans the shot and writes Blender Python"，作者一手帖 [@0xDipper_pol](https://x.com/0xDipper_pol/status/2136210282552734107)（2026-12-25 05:19 UTC）；与 41 号同源（README 致谢 0xCodez/astra-3d-studio） | 作者补 LICENSE（或书面授权） |
| 47 | Downhill — Apple silicon 原生单板滑雪游戏，Objective-C++ / Metal | [ethanplusai/downhill](https://github.com/ethanplusai/downhill)（★22，2026-12-25 时点）· MIT | **仅第三方转述、缺作者一手证据，待作者一手说明或仓库补充文档后再议**。README / CONTRIBUTING / 代码 / 提交信息全无 Astra / Opus 字样；X 上只有第三方 [@AIVideoGaming](https://x.com/AIVideoGaming/status/2136205285693788647)（2026-12-24）转述并引作者 Ethan 的 Reddit 帖：Opus 5.6 建实时 3D 渲染器、Astra 6.3 做性能/集成/测试；作者本人 X 上未找到一手帖 | 作者本人 X 帖或仓库文档明确说明模型分工 |
| 48 | Aurora 5 · Atelier — 持久模式整夜跑出的 WebGL2 开放世界驾驶游戏 | [thefuturrjfhejh/aurora-atelier](https://github.com/thefuturrjfhejh/aurora-atelier)（★2，2026-12-25 时点）· **无 LICENSE 文件** | **无 LICENSE 文件，未收录**；取得授权后可复核再收。README 只写 "built with OpenAI Codex"，未提模型名；Astra 6.3 + 持久模式（约 7 小时）来自作者一手帖 [@SadAlbert10](https://x.com/SadAlbert10/status/2133264841557324229)（2026-12-17 02:15 UTC，引 12-12 原帖）——归属证据也在作者帖这一层，但许可这一条先卡住 | 作者补 LICENSE（或书面授权）；届时归属按"作者 X 帖、README 未提"标注 |

## 相关来源（未进正式来源表，留档）

- 41 号：X 帖无（README 自身有证据）；仓库 README 来自 <https://github.com/0xCodez/astra-3d-studio>。
- 42 号：一手帖 <https://x.com/0xDipper_pol/status/2136210282552734107>。
- 47 号：第三方转述帖 <https://x.com/AIVideoGaming/status/2136205285693788647>（引 Reddit r/vibecoding comments/1yrvpih）。
- 48 号：作者一手帖 <https://x.com/SadAlbert10/status/2133264841557324229>。

以上均未 clone、未安装、未运行任何代码；数字为作者自报、未复现。来源表（`sources.md`）不再给这四条占位；上一篇 commit 5e62023 里 41/42/48 的正式条目与 S 行已删，如需回看请查 git 历史（commit `4ab03d9`）。
