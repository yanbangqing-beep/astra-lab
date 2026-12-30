# Astra Lab

**An index of open-source projects, tools and brief templates built with GPT-6.3 Astra** — each entry carries a source, a license where one is confirmed, and a plain note on whether the model's part is verified. English first; the Simplified Chinese edition lives in [README.zh-CN.md](README.zh-CN.md), and `README.en.md` redirects here.

> Updated 2026-12-30 · 76 entries (50 builds + 18 tools and infrastructure + 8 research and tests) · 5 brief templates · every entry sourced · 10 new entries (69, 70, 71, 72, 73, 74 builds; 75, 76, 77, 78 research)

GPT-6.3 Astra shipped **2026-12-11** in ChatGPT, Codex and the API (`gpt-6.3-astra`). This is not a news feed. It collects **samples you can pass back to the model**: what got built, with what stack, briefed how, and how "done" was judged. Numbers are author-reported unless marked as checked by us.

For agents: [`llms.txt`](llms.txt) flattens all 76 entries into one page with grouping, file notes and citation rules.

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
| [Orbit](https://github.com/ashhart/Orbit) | A native iPhone/iPad fleet console: screen sharing, SSH, SFTP, tmux workspaces, Tailscale and Watch widgets; the author says GPT-6.3 Astra built it overnight (repo README does not name the model) | MIT |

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
| [symplect3d](https://github.com/tuzuminami/symplect3d) | CUDA-free Rust 3D physics & CPU ray tracer rendering procedural films from formulas; Beauty/Clay QA pairs and 13 prompt recipes | MIT |
| [Edinburgh Through the Lens](https://github.com/w1379/Edinburgh-Through-the-Lens) | A procedural Blender rebuild of Edinburgh's Old Town: 14 stills, a 44-second film, 14 camera moves and two 360° views | code MIT / scene & film CC BY 4.0 |
| [Windbell Harbour](https://github.com/river031167-alt/windbell-harbour) | A bilingual Three.js harbour inside a glass sphere where a cat's knock rhythm is remembered; build and verify scripts plus raw prompts | MIT |
| [Theaters of 1942–1944](https://github.com/ronak14p/theaters-of-1942-1944) | Three 90-second procedural WWII dioramas (Omaha, Bastogne, Midway) with free orbit, field cards and Playwright checks | MIT |
| [Blubber Blitz](https://github.com/asj252/blubber-blitz) | A 3D browser survival game where body-fat % is attack and log mass is health, fitted to 169 species; playtest-driven prompt rounds | MIT |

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
| [Moonbloom](https://github.com/ChetasLua/moonbloom) | 10,000,000 colored ellipses fitted to render an 8K wallpaper offline on CPU; 283 MiB runnable scene and numerical verifier | MIT |

### D · Hardware & making

| Project | Description | License |
| --- | --- | --- |
| [Conversation Device Prototype](https://x.com/OpenAI/status/2117692477947641954) | An OpenAI device prototype (enclosure/PCB/UI) designed with Astra in a week | not stated |
| [Sloop Studio](https://willfrancis.com/gpt-6-3-astra-review/) | Programming a $60 hardware synth; 71 params & 16 steps read back identical | not stated |
| [BarkLM](https://github.com/GudevPatrik/BarkLM) | An 18 ms on-device dog-bark detector feeding Astra's intent classifier | MIT |
| [blood-pico](https://github.com/chalkers/blood-pico) | A bare-metal Blood-language Game Boy (DMG) emulator on a Pico (RP2350) | MIT |
| [ESPgotchi](https://github.com/yungbose/ESPgotchi) | A custom tamagotchi of the author's dog on an ESP-Mosaico: C-rendered fur, slime & shadows at 29–60 fps; GPT-6.3 Astra wrote the engine, Opus 5.6 modelled the dog | Apache-2.0 code / CC BY-NC-SA 4.0 artwork |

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
| [DexHarness](https://github.com/krafton-ai/DexHarness) | KRAFTON AI's harness learning for dexterous robot hands: raises GPT-6.3 Astra from 44.7% to 76.3% on DexBench (56.3% → 67.5% on HandsOn, 40% → 70% on a real robot) | Apache-2.0 |
| [XN-agent-link](https://github.com/xiangningzz/XN-agent-link) | A local Skill letting Codex (GPT-6.3 Astra) and Antigravity (Gemini Neon) dispatch work, review each other read-only and leave notes | MIT |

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
| [emery-cars](https://github.com/crmne/emery-cars) | 30 GPT-6.3 Astra agents each write a voxel sports car in Emery, Rust, Rattle, Blood or Ruby; tokens, lines & timings published | MIT |
| [physics-tower](https://github.com/petergpt/physics-tower) | Eight models simulate a 30-block physics tower in as few JS lines as possible; 39 submissions, code & offline viewer | MIT |
| [intact-zero-hl](https://github.com/copula-lab/intact-zero-hl) | A 5,099-byte pure-Python heuristic policy solves 5 bimanual PiPER MuJoCo tasks with zero demos; 2,500/2,500 held-out seeds | MIT |
| [cable-car-bench](https://github.com/cderinbogaz/cable-car-bench) | One 3,280-char prompt, two procedural Blender streets: GPT-6.3 Astra Medium vs GLM-5.3, 307-frame comparison and $1.16 remote render bill | MIT |
| [codex-reasoning-audit](https://github.com/supermeipork/codex-reasoning-audit) | 151 sessions / 54,292 reasoning turns, 8 isolated A/B runs and SSE captures audit GPT-6.3-Astra's reasoning drop; config fix gives 6.4× | MIT |
| [two-real-tasks-benchmark](https://github.com/megamen32/two-real-tasks-benchmark) | Opus 5.6, GPT-6.2 Sol and GPT-6.3 Astra on two real tasks with scored checks; Astra consumes 1.87× the weekly limit per token vs Sol | MIT |

---

## Latest additions

Ten entries added 2026-12-30 (details in the [project library](catalog/02-projects.md)):

| Project | What it is | License |
| --- | --- | --- |
| [Orbit](https://github.com/ashhart/Orbit) | Native iPhone/iPad fleet console: screen sharing, SSH, SFTP, tmux workspaces, Tailscale and Watch widgets; the author says GPT-6.3 Astra built it in one overnight session | MIT |
| [Edinburgh Through the Lens](https://github.com/w1379/Edinburgh-Through-the-Lens) | Procedural Blender rebuild of Edinburgh's Old Town: 14 stills, a 44-second film, 14 camera moves and two 360° views; catch-up entry created 12-12 | MIT code / CC BY 4.0 scene & film |
| [Windbell Harbour](https://github.com/river031167-alt/windbell-harbour) | Bilingual Three.js harbour inside a glass sphere: the cat's knock rhythm (up to 8 knocks) is remembered and replayed on the voyage home; prompts and process notes published | MIT |
| [Theaters of 1942–1944](https://github.com/ronak14p/theaters-of-1942-1944) | Three 90-second procedural WWII dioramas (Omaha, Bastogne, Midway) with director rails, free orbit, field cards, live strikes, Web Audio and Playwright checks | MIT |
| [Blubber Blitz](https://github.com/asj252/blubber-blitz) | A 3D survival game where body-fat % is attack and log mass is health; 169-species fat-scaling data and playtest-driven prompts published | MIT |
| [Moonbloom](https://github.com/ChetasLua/moonbloom) | 10,000,000 colored ellipses render a 7680×4320 wallpaper offline on CPU; 283 MiB runnable numeric scene, MATH.md and a double-precision verifier | MIT |
| [intact-zero-hl](https://github.com/copula-lab/intact-zero-hl) | 5,099-byte pure-Python heuristic policy solves 5 contact-rich bimanual PiPER tasks in MuJoCo, zero demos; 2,500/2,500 frozen held-out seeds pass | MIT |
| [cable-car-bench](https://github.com/cderinbogaz/cable-car-bench) | Same 3,280-char prompt to GPT-6.3 Astra Medium (Codex) and GLM-5.3 (OpenCode) for a procedural Blender street; 307-frame comparison, builders and $1.16 GPU bill | MIT |
| [codex-reasoning-audit](https://github.com/supermeipork/codex-reasoning-audit) | 151 sessions / 54,292 reasoning turns, 8 isolated A/B runs and SSE captures audit GPT-6.3-Astra's reasoning drop; config override gives 6.4×–10.5× | MIT |
| [two-real-tasks-benchmark](https://github.com/megamen32/two-real-tasks-benchmark) | Opus 5.6, GPT-6.2 Sol and GPT-6.3 Astra on two real tasks; Astra scores 95/100 and 22/100, uses 1.88% of the Pro 20x weekly limit and 1.87× Sol's limit per token | MIT |

Added 2026-12-29: [symplect3d](https://github.com/tuzuminami/symplect3d) (MIT) · [ESPgotchi](https://github.com/yungbose/ESPgotchi) (Apache-2.0 code / CC BY-NC-SA 4.0 artwork) · [DexHarness](https://github.com/krafton-ai/DexHarness) (Apache-2.0) · [XN-agent-link](https://github.com/xiangningzz/XN-agent-link) (MIT) · [emery-cars](https://github.com/crmne/emery-cars) (MIT) · [physics-tower](https://github.com/petergpt/physics-tower) (MIT).

Added 2026-12-28: [astra-hand](https://github.com/petergpt/astra-hand) (MIT) · [Ravine](https://github.com/diffusionstudio/procedural-webgpu-vegitation) (MIT) · [Pizza Lab](https://github.com/MarcusElwin/pizzalab-bench) (MIT code / CC BY 4.0 data) · [cpp-3d-styles](https://github.com/petergpt/cpp-3d-styles) (MIT) · [polygon-tilings](https://github.com/iandoxsee/polygon-tilings) (Apache-2.0) · [3DAnimals](https://github.com/3DAnimals/3DAnimals) (MIT; related tool, no Astra evidence).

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
