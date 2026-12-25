# Astra Lab

**A curated index of things built with GPT‑6.3 Astra** — open-source projects, tools and reusable briefs, each with a source, a licence and a plain judgement of whether you can brief it again. Bilingual: [中文主入口](README.md).

> Updated 2026-12-25 · 44 entries (28 builds + 11 tools and infrastructure + 5 research and tests) · 5 brief templates · every entry sourced · 5 new entries today (40, 43, 45, 46 builds; 44 tool)

GPT‑6.3 Astra shipped **2026-12-11** in ChatGPT, Codex and the API (`gpt-6.3-astra`). This is not a news feed. It collects **samples you can hand back to the model**: what got built, with what stack, briefed how, and how "done" was judged. Numbers are author-reported unless marked as checked by us.

**On this page:** [Latest open-source projects](#latest-open-source-projects--最新开源项目) · [Five ways in](#five-ways-in--五条上手路径) · [Contents](#contents--目录) · [Five brief templates](#five-brief-templates-ae--5-个简报模板-ae) · [Worked example](#worked-example--一个例子) · [What gets in](#what-gets-in--收录标准) · [Cadence](#cadence--更新节奏) · [License](#license--许可)

---

## Latest open-source projects · 最新开源项目

Five entries added 2026-12-25 (details in the [project library](catalog/02-projects.md)). Separately: 41/42/48 have no LICENSE file and 47 is third-party-only, so they were moved out of the formal entries — see the [internal candidates list](candidates.md).

- **40 · [nano-code2video / nanolize](catalog/02-projects.md#40-nano-code2video--nanolize--用公开模型复现gpt-ada-同款4k-代码视频--63)** — NVlabs' multi-agent pipeline turns a written brief into a 4K code-generated film; "Rally in the Rain" is one 40 s shot, 515 agent sessions / $4,518.60 / 33 h (mixed models, not Astra alone). Repo: [NVlabs/nanolize](https://github.com/NVlabs/nanolize) (Apache-2.0)
- **43 · [blood-pico](catalog/02-projects.md#43-blood-pico--用-blood-语言在树莓派-pico-rp2350-上写-game-boy-模拟器--63)** — a Game Boy emulator in the Blood language on a bare-metal Raspberry Pi Pico (RP2350); Astra's involvement is documented only in the author's X post. Repo: [chalkers/blood-pico](https://github.com/chalkers/blood-pico) (MIT)
- **44 · [TEMPU](catalog/02-projects.md#44-tempu--给-codex默认-gpt-63-astra在-daw-里干活的工具不是-astra-自制作品--63)** (tool, group F) — a tool that lets Codex (default `gpt-6.3-astra`), Claude Code or local Ollama work inside an open-source macOS DAW; not a work made by Astra. Source MIT, official download $29. Repo: [ethanplusai/tempu](https://github.com/ethanplusai/tempu) (MIT)
- **45 · [Anime Train](catalog/02-projects.md#45-anime-train--gpt-63-astra-写的-33-秒动漫镜头镰仓踏切blender-52--63)** — a 33-second anime scene at a Kamakura railway crossing; GPT-6.3 Astra wrote the 7,315 lines of Python in Voyager, 24 render versions published. Repo: [noircpu/anime-train](https://github.com/noircpu/anime-train) (code MIT / Blender file CC BY 4.0)
- **46 · [blind-crest](catalog/02-projects.md#46-blind-crest--头盔视角的-threejs-摩托车竞速--63)** — a helmet-camera Three.js motorcycle racer (1.87 km, three bikes, 180 Hz physics); Astra attribution appears only in the author's X post, not in the repo. Repo: [zavrenn/blind-crest](https://github.com/zavrenn/blind-crest) (MIT)

Also worth a first look: **39** [awesome-astra-side-channel](catalog/02-projects.md#39-awesome-astra-side-channel--90-条侧信道动手测试笔杆按键声反光唇读--63) · **38** [unity-codex-astra-games](catalog/02-projects.md#38-unity-codex-astra-games--让-codex-真去看-unity-的-game-视图--63) · **36** [101-percent-of-astra-6.3](catalog/02-projects.md#36-101-percent-of-astra-63--16-个-agent-skills-给-astra-换一套工作习惯--63) · **37** [astra-lint](catalog/02-projects.md#37-astra-lint--在-astra-读-agentsmd-之前先给规则做体检--63) · **32** [DUT-Modeling](catalog/02-projects.md#32-dut-modeling--24-小时持续模式从空场景重建大连理工凌水校区--63)

---

## Five ways in · 五条上手路径

| You want to build | Start with | Typical output |
| --- | --- | --- |
| A page, a small tool, an internal judging surface | [Brief C](catalog/03-briefs.md) + [Toolchain](catalog/04-toolchain.md) | single-file HTML, deployed site |
| A browser game or 3D scene | [Projects · games](catalog/02-projects.md#b) + Persistent mode | Three.js game, interactive 3D replay ([46 blind-crest](catalog/02-projects.md#46-blind-crest--头盔视角的-threejs-摩托车竞速--63)) |
| Video, animation, narration; code-generated 3D films | [Projects · A/V](catalog/02-projects.md#c) ([40 nanolize](catalog/02-projects.md#40-nano-code2video--nanolize--用公开模型复现gpt-ada-同款4k-代码视频--63) / [45 Anime Train](catalog/02-projects.md#45-anime-train--gpt-63-astra-写的-33-秒动漫镜头镰仓踏切blender-52--63)) + native A/V input | animation, lip/timing alignment, re-edits, Blender films |
| Hardware or physical prototypes | [Brief E](catalog/03-briefs.md) + [Projects · group D](catalog/02-projects.md#d) ([43 blood-pico](catalog/02-projects.md#43-blood-pico--用-blood-语言在树莓派-pico-rp2350-上写-game-boy-模拟器--63)) | enclosure/PCB/firmware prototype (human review still required) |
| Making the model itself easier to use: shell, orchestration, plumbing, verification | [Tools and infrastructure · group F](catalog/02-projects.md#f-给模型做的工具与基建不是产出是让别人用上它的东西) (incl. [44 TEMPU](catalog/02-projects.md#44-tempu--给-codex默认-gpt-63-astra在-daw-里干活的工具不是-astra-自制作品--63): Codex inside a DAW) | harness config, multi-agent topology, self-hosted gateway, attribution tool, DAW workbench |

---

## Five brief templates A–E · 5 个简报模板 A–E

Copy-paste briefs with acceptance checks: [catalog/03-briefs.md](catalog/03-briefs.md)

- **A · Brief from the next action** — you can't name the deliverable, but you know what you'll do once you have it; build the judging surface first (cf. MeTube).
- **B · Brief with an acceptance function** — before opening Persistent mode, write down "done" as a testable number (cf. 28 test runs all finishing).
- **C · Build a judging surface** — for taste/copy decisions, build an anonymous, shuffleable comparison UI before choosing.
- **D · Align against audio/video** — given reference footage, produce captions, animation or cut points; follow real pacing, give millisecond timecodes with evidence.
- **E · Staged delivery** — hardware or complex assemblies in four gates, each with a verifiable artefact (STL, block diagram, clickable prototype).

---

## Contents · 目录

- [01 · What the model actually does](catalog/01-official.md)
- [02 · Project library](catalog/02-projects.md) — **44 entries**: 28 builds + 11 tools and infrastructure + 5 research and tests, grouped by output type
- [03 · Brief templates](catalog/03-briefs.md) — five copy-paste briefs (A–E) with acceptance checks
- [04 · Toolchain](catalog/04-toolchain.md) — Codex, MCP, stacks, deployment
- [05 · Quota and cost](catalog/05-cost.md) — official numbers vs community measurements
- [Sources](sources.md) — every URL, date and evidence level (S1–S52)
- [Internal candidates](candidates.md) — projects not in the formal entries (no LICENSE or third-party-only), kept for the record and not counted
- [llms.txt](llms.txt) — one-page flattening for agents
- [中文主入口](README.md)

---

## Worked example · 一个例子

Will Francis wanted to test YouTube titles and thumbnails. Instead of asking for "10 titles", he handed over **the step after the titles**: put the candidates into a fake YouTube feed next to real competitors and pick by "would I click this?".

The model built **MeTube** — an unrequested judging surface with shuffling, per-item swaps, and saved picks. He never asked for a tool and never wrote "build me tools" into custom instructions.

That pattern — *infer the real intent, build the judging surface first* — recurs throughout the project library. Which is why a good brief states what you will do **after** you get the result.

---

## What gets in · 收录标准

**In:** working output (link/video/repo) · model version labelled (6.3 vs 6.x kept separate) · author and date · stack or brief noted · something reusable.

**Out:** benchmark screenshots · unverifiable claims · "it's insane" reposts · dead links.

If a case only has a demo video and no working URL, it is labelled `video`, never `playable`.

**Authors are told when they are indexed**: each new entry comes with a correction issue in the author's own repo — what we wrote, where the numbers came from (unreproduced by default), and an offer to reword or remove it. We don't write what an author didn't say; if they point out an error we fix it on the spot.

## Contributing

Open an issue or PR with: output link, model version, author, date, and one line on what it solves. Missing fields get sent back — we don't guess.

## Cadence · 更新节奏

Weekly scan: run `python3 scripts/find-candidates.py` (wide searches → dedupe → drop entries already in the catalog and categories this index does not carry → sort by stars), then review by hand before anything is added to the [project library](catalog/02-projects.md) and to the counts at the top; `scripts/check-counts.py` blocks count drift and `scripts/check-links.sh` checks dead links (x.com / reddit are skipped: anti-bot). Submissions use the [issue form](.github/ISSUE_TEMPLATE/submit-project.yml).

## License · 许可

Text is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Third-party projects, screenshots and videos remain the property of their authors; this repo only indexes and summarises.
