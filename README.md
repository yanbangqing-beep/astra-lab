# Astra Lab

**An index of open-source projects, tools and brief templates built with GPT-6.3 Astra** — each entry carries a source, a license where one is confirmed, and a plain note on whether the model's part is verified. English first; the Simplified Chinese edition lives in [README.zh-CN.md](README.zh-CN.md), and `README.en.md` redirects here.

> Updated 2026-12-28 · 60 entries (42 builds + 16 tools and infrastructure + 2 research and tests) · 5 brief templates · every entry sourced · 6 new entries (57, 58, 60 builds; 59, 61 research; 62 related tool)

GPT-6.3 Astra shipped **2026-12-11** in ChatGPT, Codex and the API (`gpt-6.3-astra`). This is not a news feed. It collects **samples you can pass back to the model**: what got built, with what stack, briefed how, and how "done" was judged. Numbers are author-reported unless marked as checked by us.

For agents: [`llms.txt`](llms.txt) flattens all 60 entries into one page with grouping, file notes and citation rules.

**On this page:** [Project index](#project-index) · [Latest additions](#latest-additions) · [Five ways in](#five-ways-in) · [Brief templates A–E](#brief-templates-ae) · [Worked example](#worked-example) · [What gets in](#what-gets-in) · [Cadence](#cadence) · [License](#license)

---

## Project index

Full details — notes, English line, sources, model attribution and license caveats — live in the [project library](catalog/02-projects.md). Project names link straight to the real repository; where there is no repo, the name links to the original source (author post, review, official page or playable demo). **License** is stated only where confirmed; "not stated" means the entry did not carry a confirmed license. Entries 1–39 are kept as originally written under the older rules.

### A · Judging surfaces & small tools

| Project | Description | License |
| --- | --- | --- |
| [MeTube](https://willfrancis.com/gpt-6-3-astra-review/) | Blind-test YouTube titles & thumbnails in a fake feed | not stated |
| [ReelDrop](https://willfrancis.com/gpt-6-3-astra-review/) | A Mac YouTube downloader built in ~10 minutes | not stated |
| [Voiceover Workbench](https://willfrancis.com/gpt-6-3-astra-review/) | Record narration freely; model retimes animation & captions to it | not stated |
| [Academic Figure Generator](https://github.com/Fanglei-Liu/Academic-Figure-Generator-OpenAI) | Paper passages → editable scientific figures (local SVG/PDF) | not stated |

### B · Browser games & 3D scenes

| Project | Description | License |
| --- | --- | --- |
| [Storm Passage](https://willfrancis.com/gpt-6-3-astra-review/) | A playable storm-sailboat game from one prompt in ~18 min | not stated |
| [Inside Music Studio](https://willfrancis.com/gpt-6-3-astra-review/) | Demucs stems turned into a fly-through 3D terrain | not stated |
| [Fabric Lab (filament)](https://x.com/liyue_ai/status/2126338898959958133) | A tearable-cloth interactive toy (Chinese case) | not stated |
| [Melee Royale](https://x.com/neelmango/status/2099529789833113601) | An old GameCube game rebuilt as a 100-player browser battle royale | not stated |
| [Mini-4WD Racer (storm-race)](https://x.com/BubuStd/status/2096587056755638553) | A playable Three.js remake of the childhood Mini-4WD IP | not stated |
| [Single-file Ocean Survival](https://x.com/TokenGremlin/status/2123973599488798865) | Blender assets → Three.js packed into one self-contained HTML | not stated |
| [3D Flying Game + Hyper3D Rodin](https://x.com/alex_prompter/status/2101609011238060251) | Hyper3D Rodin over MCP; model generates 3D models and assembles a game | not stated |
| [One Shot Games ×2](https://github.com/Ayi1337/gpt6-astra-one-shot-games) | Two one-shot games; original prompts and outputs published | not stated |
| [Gensokyo-3D](https://github.com/Chaotic-Pendulum/Gensokyo-3D) | A procedurally built Gensokyo world: 33 regions, 2,863 enterable rooms | MIT |
| [salmon-run](https://github.com/petergpt/salmon-run) | A salmon swimming upstream in WebGPU, with a 30-second film | MIT |
| [DUT-Modeling](https://github.com/ruihong1109-ctrl/DUT-Modeling) | 24 h persistent mode rebuilds a full university campus in Blender | code MIT / model CC BY 4.0 |
| [astra-char-motion](https://github.com/keijiro/astra-char-motion) | Robot walk & punch without mocap or animation clips | not stated |
| [blind-crest](https://github.com/zavrenn/blind-crest) | A helmet-camera Three.js motorcycle racer (1.87 km, 3 bikes) | MIT |
| [micro-voice-isolation](https://github.com/MrFruitDude/micro-voice-isolation) | Rust streaming filter: keeps the nearest speaker, silences the room for ASR | Apache-2.0 |
| [Changthang Drive](https://github.com/www222fff/changthang-drive) | A 7.69 MB single-file Three.js off-road drive across the Tibetan plateau; Astra attribution in author posts only | ISC |
| [EVENT HORIZON · 12 Lights of Astra](https://github.com/mevlanayalcin/astra-horizon) | A 51 KB single-file WebGL2 black hole ray tracer with playable orbital flight, written by Astra in two sessions | MIT |
| [Dino Forest](https://github.com/imjenseits/DinoForest) | A 14-hour Unreal Engine 5.9 C++ dinosaur game built with Opus 5.6 + GPT-6.3 Astra (Astra attribution in author post only) | MIT |
| [astra-hand](https://github.com/petergpt/astra-hand) | Six sequential C++20 procedural 3D hands by Astra, $10 → $500 cumulative token budget, with an offline renderer and a full cost ledger | MIT |
| [Ravine](https://github.com/diffusionstudio/procedural-webgpu-vegitation) | Real-time WebGPU waterfall and rainforest generated procedurally in Rust/WASM; Astra attribution in the author post only | MIT |

### C · Audio, video & multimodal

| Project | Description | License |
| --- | --- | --- |
| [3D Football Replay](https://willfrancis.com/gpt-6-3-astra-review/) | A 3D reconstruction of a TV football goal with movable camera | not stated |
| [Tennis Rally → 3D Trajectory](https://openai.com/index/introducing-gpt-6-3-astra/) | Racket-hit sounds used to recover a ball's 3D trajectory (official demo) | not stated |
| [UK 3D Weather Map](https://willfrancis.com/gpt-6-3-astra-review/) | A flyable 3D weather map of Britain with a scrubbable forecast | not stated |
| [22-slide PowerPoint Deck](https://willfrancis.com/gpt-6-3-astra-review/) | A 22-slide deck with model-sourced imagery and narrative pacing | not stated |
| [Liar Liar](https://github.com/Vheissu/liarliar) | A local-first video review tool flagging gesture/speech mismatches | not stated |
| [nanolize](https://github.com/NVlabs/nanolize) | NVlabs' Code2Video pipeline: a written brief → a 4K code-generated film | Apache-2.0 |
| [anime-train](https://github.com/noircpu/anime-train) | A 33-second Kamakura crossing anime scene; 7,315 lines of Python by Astra | src MIT / Blender CC BY 4.0 |
| [GOAT-BENCH](https://github.com/rpinho/goat-bench) | 4 sports, 40 legends, 22 models judge athletes blind, then with names; Astra is a subject and a referee | CC BY 4.0 (README; no LICENSE file) |
| [First Breath](https://github.com/simonmesmith/first-breath) | A 66-second pure-code film from matter to the Singularity: Astra wrote a custom C++ ray tracer and beat-synced 9 worlds | MIT code / CC BY 4.0 film |

### D · Hardware & making

| Project | Description | License |
| --- | --- | --- |
| [Conversation Device Prototype](https://x.com/OpenAI/status/2117692477947641954) | An OpenAI device prototype (enclosure/PCB/UI) designed with Astra in a week | not stated |
| [Sloop Studio](https://willfrancis.com/gpt-6-3-astra-review/) | Programming a $60 hardware synth; 71 params & 16 steps read back identical | not stated |
| [BarkLM](https://github.com/GudevPatrik/BarkLM) | An 18 ms on-device dog-bark detector feeding Astra's intent classifier | MIT |
| [blood-pico](https://github.com/chalkers/blood-pico) | A bare-metal Blood-language Game Boy (DMG) emulator on a Pico (RP2350) | MIT |

### E · Coding & reasoning stress tests

| Project | Description | License |
| --- | --- | --- |
| [Sunday Crossword](https://willfrancis.com/gpt-6-3-astra-review/) | A same-prompt multi-model blind test: Astra wins at 17.5/20 | not stated |
| [Official End-to-end Trio](https://openai.com/index/introducing-gpt-6-3-astra/) | A web page that only makes sense written start-to-finish | not stated |

### F · Tools & infrastructure built for the model

| Project | Description | License |
| --- | --- | --- |
| [FreeHand](https://github.com/microsoft/FreeHand) | Microsoft's harness stripped down to a single bash tool | not stated |
| [ldraw-nova](https://github.com/anteloc/ldraw-nova) | An agent pipeline for building LDraw models end to end | not stated |
| [codex-astra-luna-orchestrator](https://github.com/donvito/codex-astra-luna-orchestrator) | A Codex profile installer: Astra as brain, Luna as hands | not stated |
| [codex-pooler](https://github.com/icoretech/codex-pooler) | A self-hosted Codex gateway (Elixir) for a team | not stated |
| [ModelTrace](https://github.com/xqy2006/ModelTrace) | An active attribution tool asking first: is this really that model? | not stated |
| [Astra-Ares](https://github.com/miuuyy/Astra-Ares) | Dynamically raising reasoning effort per task | not stated |
| [RuoCun](https://github.com/hmmgotit/RuoCun) | A coding agent taught through a Chinese course (21 chapters) | not stated |
| [101-percent-of-astra-6.3](https://github.com/51bodila/101-percent-of-astra-6.3) | 16 Agent Skills + 10 AGENTS.md rules to change Astra's working habits | MIT |
| [astra-lint](https://github.com/Gipppp121/astra-lint) | A static linter for AGENTS.md, SKILL.md and Codex config | MIT |
| [unity-codex-astra-games](https://github.com/akhilm2223/unity-codex-astra-games) | Codex skills + C# tools that actually look at Unity's Game view | MIT |
| [TEMPU](https://github.com/ethanplusai/tempu) | A tool letting Codex work inside a macOS DAW — not a work made by Astra | MIT ($29 installer) |
| [codex-gemini-config](https://github.com/justianbuilds/codex-gemini-config) | Shared AGENTS.md / rules for Codex (Astra) + Antigravity, plus a read-only config auditor | MIT |
| [Kanadeus](https://github.com/Linaqruf/kanadeus) | A 2D character studio: a coding agent redraws an illustration into layers and an Iki rig, then returns for frame-pinned notes; Astra is only named as a possible agent in the author's post | Apache-2.0 (Iki MIT) |
| [3DAnimals](https://github.com/3DAnimals/3DAnimals) | Related tool / extension reference: MagicPony, 3D-Fauna and Ponymation in one repo — single-image mesh reconstruction and motion for animals; no Astra involvement or integration claimed | MIT |

### G · Research: the model as subject

| Project | Description | License |
| --- | --- | --- |
| [RoboICL](https://github.com/Mosi-AI/RoboICL) | Few-shot robot manipulation on the RoboDojo benchmark | not stated |
| [PyRUA-Lean](https://github.com/DAGroup-PKU/PyRUA-Lean) | Robot agents: write code instead of calling tools; fewer tokens, higher success | not stated |
| [awesome-astra-side-channel](https://github.com/sumleo/awesome-astra-side-channel) | 90 hands-on side-channel tests: pen, keystrokes, reflections, lip-reading | not stated |
| [Versal](https://github.com/LatentVerseTech/Versal) | Cross-embodiment robot manipulation model; Astra is the upper planning brain | CC BY-NC 4.0 |
| [Few-shot ImageNet](https://github.com/dangxingyu/few-shot-imagenet) | GPT-6.3 Astra's 742-line gradient-free classifier vs tuned ResNets at 5–50 shots per class | MIT |
| [Pizza Lab](https://github.com/MarcusElwin/pizzalab-bench) | 100 fictional pizzerias with hidden physics and a spec sheet that may be wrong; Astra scores 69.5, top of the public set | MIT code / CC BY 4.0 data |
| [cpp-3d-styles](https://github.com/petergpt/cpp-3d-styles) | 630 reusable C++ 3D style recipes and 16 longer films; the author says Astra 6.3 made them | MIT |
| [polygon-tilings](https://github.com/iandoxsee/polygon-tilings) | 12 polygon-tiling research notes + 6 follow-up investigations with verification code; README states heavy Astra use | Apache-2.0 |

---

## Latest additions

Six entries added 2026-12-28 (details in the [project library](catalog/02-projects.md)):

| Project | What it is | License |
| --- | --- | --- |
| [astra-hand](https://github.com/petergpt/astra-hand) | Six versions of a procedural C++20 3D hand, each refined by GPT-6.3-Astra on top of the last, $10 → $500 cumulative API-equivalent cost, eight gestures, 4K hash baseline and browser comparison viewer | MIT |
| [Ravine](https://github.com/diffusionstudio/procedural-webgpu-vegitation) | Rust/WASM + WebGPU waterfall and rainforest with zero 3D assets; attribution in the author's X post only, README does not name the model | MIT |
| [Pizza Lab](https://github.com/MarcusElwin/pizzalab-bench) | Benchmark of 100 pizzerias with hidden physics and a possibly wrong spec sheet; Astra 69.5 vs 46.7 for trusting the spec sheet, 100 kitchens public | MIT code / CC BY 4.0 data |
| [cpp-3d-styles](https://github.com/petergpt/cpp-3d-styles) | 630 C++ 3D style recipes + 16 longer films, each with clip, recipe and source; the author credits Astra 6.3 | MIT |
| [polygon-tilings](https://github.com/iandoxsee/polygon-tilings) | 18 polygon-tiling research notes (12 main + 6 follow-ups) with Python/C++ verification; README states heavy Astra use across proofs, code and writing | Apache-2.0 |
| [3DAnimals](https://github.com/3DAnimals/3DAnimals) | Unified Codebase for MagicPony (category-specific single-image articulated 3D animals), 3D-Fauna (pan-category quadruped reconstruction) and Ponymation (articulated animal motion generation); listed as a related tool / extension reference — no Astra evidence or integration | MIT |

Added 2026-12-27: [Kanadeus](https://github.com/Linaqruf/kanadeus) (Apache-2.0; not an Astra-built project) · [First Breath](https://github.com/simonmesmith/first-breath) (code MIT / film CC BY 4.0) · [Changthang Drive](https://github.com/www222fff/changthang-drive) (ISC) · [EVENT HORIZON · 12 Lights of Astra](https://github.com/mevlanayalcin/astra-horizon) (MIT) · [Few-shot ImageNet](https://github.com/dangxingyu/few-shot-imagenet) (MIT) · [Dino Forest](https://github.com/imjenseits/DinoForest) (MIT).

Added 2026-12-26: [micro-voice-isolation](https://github.com/MrFruitDude/micro-voice-isolation) (Apache-2.0) · [GOAT-BENCH](https://github.com/rpinho/goat-bench) (CC BY 4.0) · [Versal](https://github.com/LatentVerseTech/Versal) (CC BY-NC 4.0) · [codex-gemini-config](https://github.com/justianbuilds/codex-gemini-config) (MIT).

Added 2026-12-25: [nanolize](https://github.com/NVlabs/nanolize) (Apache-2.0) · [blood-pico](https://github.com/chalkers/blood-pico) (MIT) · [TEMPU](https://github.com/ethanplusai/tempu) (MIT; $29 installer; not an Astra work) · [anime-train](https://github.com/noircpu/anime-train) (src MIT / Blender CC BY 4.0) · [blind-crest](https://github.com/zavrenn/blind-crest) (MIT).

Also worth a first look: [awesome-astra-side-channel](https://github.com/sumleo/awesome-astra-side-channel) (90 side-channel tests) · [unity-codex-astra-games](https://github.com/akhilm2223/unity-codex-astra-games) · [101-percent-of-astra-6.3](https://github.com/51bodila/101-percent-of-astra-6.3) · [astra-lint](https://github.com/Gipppp121/astra-lint) · [DUT-Modeling](https://github.com/ruihong1109-ctrl/DUT-Modeling)

---

## Five ways in

| You want to build | Start with | Typical output |
| --- | --- | --- |
| A page, small tool, judging surface | [Brief C](catalog/03-briefs.md) + [Toolchain](catalog/04-toolchain.md) | single-file HTML, site |
| A browser game or 3D scene | [Gaming](catalog/02-projects.md#b) + Persistent mode | Three.js game, 3D replay |
| Video, animation, 3D films | [A/V](catalog/02-projects.md#c) + native A/V input | animation, lip sync, Blender film |
| Hardware or physical prototypes | [Brief E](catalog/03-briefs.md) + [D](catalog/02-projects.md#d) | enclosure, PCB, firmware |
| Making the model easier to use | [Tools · F](catalog/02-projects.md#f-给模型做的工具与基建不是产出是让别人用上它的东西) | harness, orchestration, gateway |

> On a phone the tables scroll sideways a little; the [project library](catalog/02-projects.md) has the same entries grouped.

---

## Brief templates A–E

Copy-paste briefs with acceptance checks: [catalog/03-briefs.md](catalog/03-briefs.md)

- **A · Brief from the next action** — you can't name the deliverable, but you know what you'll do once you have it; build the judging surface first (cf. MeTube).
- **B · Brief with an acceptance function** — before opening Persistent mode, write down "done" as a testable number (cf. 28 test runs all finishing).
- **C · Build a judging surface** — for taste/copy decisions, build an anonymous, shuffleable comparison UI before choosing.
- **D · Align against audio/video** — given reference footage, produce captions, animation or cut points; follow real pacing, give millisecond timecodes with evidence.
- **E · Staged delivery** — hardware or complex assemblies in four gates, each with a verifiable artefact (STL, block diagram, clickable prototype).

---

## Worked example

Will Francis wanted to test YouTube titles and thumbnails. Instead of asking for "10 titles", he handed over **the step after the titles**: put the candidates into a fake YouTube feed next to real competitors and pick by "would I click this?".

The model built **MeTube** — an unrequested judging surface with shuffling, per-item swaps, and saved picks. He never asked for a tool and never wrote "build me tools" into custom instructions.

That pattern — *infer the real intent, build the judging surface first* — recurs throughout the project library. Which is why a good brief states what you will do **after** you get the result.

---

## What gets in

**In:** working output (link/video/repo) · model version labelled (6.3 vs 6.x kept separate) · author and date · stack or brief noted · something reusable. **From 2026-12-25, new entries must also have a clear open-source license and verifiable model attribution** (repo docs or the author's own post); entries 1–39 are left as they were.

**Out:** benchmark screenshots · unverifiable claims · "it's insane" reposts · dead links.

If a case only has a demo video and no working URL, it is labelled `video`, never `playable`.

**Authors are told when they are indexed**: each new entry comes with a correction issue in the author's own repo — what we wrote, where the numbers came from (unreproduced by default), and an offer to reword or remove it. We don't write what an author didn't say.

## Contributing

Open an issue or PR with: output link, model version, author, date, and one line on what it solves. Missing fields get sent back — we don't guess.

## Cadence

Weekly scan: run `python3 scripts/find-candidates.py` (wide searches → dedupe → drop entries already in the catalog and categories this index does not carry → sort by stars), then review by hand before anything is added to the [project library](catalog/02-projects.md) and to the counts at the top; `scripts/check-counts.py` blocks count drift and `scripts/check-links.sh` checks dead links (x.com / reddit are skipped: anti-bot). Submissions use the [issue form](.github/ISSUE_TEMPLATE/submit-project.yml).

## License

Text is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Third-party projects, screenshots and videos remain the property of their authors; this repo only indexes and summarises.
