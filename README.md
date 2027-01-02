# Astra Lab

**An index of open-source projects, tools and brief templates built with GPT-6.3 Astra** — each entry carries a source, a license where one is confirmed, and a plain note on whether the model's part is verified. English first; the Simplified Chinese edition lives in [README.zh-CN.md](README.zh-CN.md), and `README.en.md` redirects here.

> Updated 2027-01-02 · 120 entries (74 builds + 22 tools and infrastructure + 24 research and tests) · 5 brief templates · every entry sourced · 15 new entries (108–116 builds; 117–122 research)

GPT-6.3 Astra shipped **2026-12-11** in ChatGPT, Codex and the API (`gpt-6.3-astra`). This is not a news feed. It collects **samples you can pass back to the model**: what got built, with what stack, briefed how, and how "done" was judged. Numbers are author-reported unless marked as checked by us.

For agents: [`llms.txt`](llms.txt) flattens all 120 entries into one page with grouping, file notes and citation rules.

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
| [nearlyMac](https://github.com/laqfromchina-maker/nearlyMac) | A Rust macOS-style desktop layer for Windows 10/11: dock, Finder, Stage Manager, menu bar, built-in apps and a WinGet App Store | MIT |
| [MX-Motion](https://github.com/DillaJS/MX-Motion) | Windows cursor & window-drag smoothing for high-refresh displays: interpolates low-polling mouse reports up to 1,000 Hz with a built-in before/after check; README says GPT-6.3 Astra wrote all original code | 0BSD |
| [Opensky](https://github.com/saadkamal/opensky) | Open-source voice/text desktop agent for macOS, Windows and Linux; README says GPT-6.3 Astra in Codex wrote the app and tests, helped cut latency and packaged all three platform builds | MIT |
| [Ringstrain](https://github.com/MeowCata/ring-strain-calc) | SMILES ring-strain calculator with table lookup, AIMNet2 opening-reaction energies and HTML reports; repo description says fully built by GPT-6.3 Astra (Persistent, 1h20m) | MIT |
| [Home Loom](https://github.com/jessica-taylor/home-loom) | Local browser branching-continuation workbench for River 1 Base; the author's X post says Astra 6.3 made it (README does not name the model) | MIT |
| [AI Home](https://github.com/Xxxd233/AI-Home) | Multi-resident AI companion backend with editable memories, household budget reservations and permissioned visits; author says GPT-6.3 Astra wrote the code | Apache-2.0 |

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
| [Stillpoint](https://github.com/Scott112358/Stillpoint) | A British seaside village in a jar: 150 residents with memories, ambitions and an economy; press Q to stop time and keep walking; built with Claude Fable 5.2 + GPT-6.3 Astra (author post; split not stated) | Apache-2.0 |
| [Minamo House](https://github.com/Sam1983Aing/minamo-house) | A flat floor plan that rises into a walkable Three.js Japanese house: Astra 6.3 built and polished it first, Opus 5.6 added detail; both builds + a 23-technique detail sheet | MIT |
| [Saint Vaire](https://github.com/Sam1983Aing/saint-vaire) | One gothic cathedral built twice in single-file Three.js — Claude Opus 5.6 (423 KB) vs GPT-6.3 Astra (849 KB), about 10 hours each | MIT |
| [Yingxian · 1056](https://github.com/lida408/yingxian-1056) | Deterministic code reconstruction of the 1056 CE Yingxian wooden pagoda: Three.js exhibition (5 visible + 4 hidden stories, 54 dougong types) and a 73-second Blender Cycles film; 6 Astra transcripts | MIT |
| [Varshavskaya](https://github.com/Rai220/varshavskaya) | A snowy Moscow courtyard rebuilt from three phone videos (77 s) by Astra 6.3 in Codex; walkable in browser, phone and VR, with a reusable AGENTS.md workflow | MIT |
| [Sonexo](https://github.com/sr3m/sonexo) | An open-source 2D/3D music map linking songs, albums, artists and genres by local, reproducible musical affinity; web + iPhone/iPad apps | MIT |
| [Pinewood 3D · Night Shift](https://github.com/Evgeny2008/Pinewood-3D-Night-Shift) | A single-file offline 3D electrical training simulator: diagnose a lighting trip and find the charger that fails at dawn; 730-transition checks + Node tests | MIT |
| [Bellweather: The Golden Trail](https://github.com/RyanBowie/bellweather) | A playable Three.js storybook harbour adventure in 8 chapters + epilogue; original town, cats and engine built with GitHub Copilot + GPT-6.3 Astra (cat designs by GPT-6.3), story version by Claude Code | MIT |
| [Neuchâtel 3D](https://github.com/jean-bovet/neuchatel-3d) | Browser 3D Neuchâtel from Swiss survey data: 3,863 buildings, six places, 1776–today history, four languages, live light/weather; code written with GPT Astra 6.3 and Claude (split not stated) | MIT code/docs; data separate |
| [Agentic Character Modeling](https://github.com/akeit0/agentic-character-modeling) | An experimental project made with Astra 6.3: six rigged 3D portraits, WebGL 2 viewer, nine-expression Face Spring demo, layered GLB export and tools | code MIT-0 / models CC0 |
| [Montréal Vice](https://github.com/fbellame/montreal-vice) | A 1:1 browser Montreal: 24 boroughs, ~179k buildings, 273k trees, 68 metro stations; GPT-6.3 Astra and Claude Opus 5.6 grow it under human direction, with per-pack model credits (1 Astra / 25 Opus packs on 2027-01-01) | MIT-0 code; data separate |
| [Astra Games](https://github.com/niukewyw/astra-games) | Four complete games built autonomously by GPT-6.3 Astra: a Unity shooter, an Unreal Engine 5.9 mech brawler and two offline Three.js games, with builds, test counts and limitations | MIT code / CC BY 4.0 assets |
| [My Advisor Uses AI](https://github.com/niukewyw/my-advisor-uses-ai) | Offline 14-day graduate-school comedy comic game built by GPT-6.3 Astra: 24 events, 72 replies, 9 endings and a thesis generator | MIT code / CC BY 4.0 assets |
| [Candy Apple Gravity](https://github.com/dotty-little-studio/candy-apple-gravity) | Interactive Three.js + Rapier piece: crack a candy apple's shell and send the shards into orbit; author X post credits GPT-6.3 Astra (repo credits OpenAI Codex) | MIT |
| [Nvidium + shaders](https://github.com/defaultunknown/nvidium-shaders) | Experimental Minecraft 26.4.1 Fabric build patching Nvidium + Iris shader compatibility with GPT-6.3 Astra high; RTX 5080 spot FPS and limits documented | LGPL-3.0 / GPL-3.0 |
| [Box KO Lab](https://github.com/kamilolczykcom/boxkolab) | 50 playable interactive 3D browser demos built in 48 hours by a local AI model with help from Opus 5.6 and Astra 6.3 (split not stated) | CC BY-SA 4.0 |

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
| [The Living Shelters](https://github.com/pradeepxkapoor/the-living-shelters) | A 40-second fictional wildlife documentary with 12 Blender shots, Python generators (MIT) and zero video-generation models; prompts, guide and 763 MB of scenes | generators MIT / scenes & film not stated |
| [Pure-Code Animation](https://github.com/vastxie/pure-code-animation) | A pure-code 1:1 recreation of a 20.7-second anime clip: Claude Opus 5.6 GLSL vs GPT-Astra 6.3 default (41 min) and persistent (~23 h); no media models or reference pixels | MIT |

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
| [Guitar Pro MCP Tools](https://github.com/LlmaS7/guitarpro-mcp-tools) | A local MCP server (32 tools) for preparing, checking and revising Guitar Pro 8 scores; README says GPT-6.3 Astra wrote the full rewrite | MIT |
| [codex-please-stop-overdefending](https://github.com/kiteretsu903/codex-please-stop-overdefending) | A general AGENTS.md (+ UI rules) that stops Codex/GPT-6.3 Astra over-defending code, offline-benchmarked on 73 real PRs and 333 runs | MIT |
| [hournull](https://github.com/davidkny22/hournull) | A read-only security-log MCP service for AI agents with per-agent scopes, search audit log and a 30-question injection benchmark; README says most code was written by GPT-6.3 Astra builder agents under Claude orchestration | Apache-2.0 |
| [Codex Fingerprint Guard](https://github.com/Deztal-Lite/codex-fingerprint-guard) | A Codex plugin that fingerprints each turn and pauses a `gpt-6.3-astra` session when it looks like another model; a tool for Astra, not an Astra-built work | MIT |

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
| [Whiteboard AI Tutor](https://github.com/molly554/whiteboard-ai-tutor) | An open-source AI whiteboard tutor with a 6-model / 288-run blind benchmark and a separate 8-question GPT-6.3 Astra pilot (7/8 both-passed) | MIT |
| [INT8 on FP4 tensor cores](https://github.com/PierreGodfard/int8_in_fp4) | Exact emulation of a frozen round-once INT8 model on FP4 tensor cores: 3.18–4.15× faster than native INT8 across three batch-8 workloads and bit-identical; GPT-6 models including Astra 6.3 and Sol built the software and report | MIT |
| [Normality of the isospectral commuting variety](https://github.com/tritonereid/type-a-isospectral-commuting-variety) | A 16-page algebraic-geometry preprint credited solely to GPT Astra 6.3: when the isospectral commuting variety is normal, plus links to parabolic invariants and affine Springer fibers (proofs await review) | CC0-1.0 |
| [Testing LLMs for Physical AI](https://github.com/StephenStephen-O/testing-llms-for-physical-ai) | Two identical robot dogs in Webots driven by GPT-6.3 Astra vs Claude Opus 5.6: both find the red ball (Astra 58 decisions/$0.61 vs Opus 33/$0.18), while idle Astra stays put; single runs with logs and replays | MIT |
| [Opus 5.6 vs Astra 6.3: five browser games](https://github.com/avenoxai/opus-astra-oyunlar) | Same prompt and clock for both models: two 8-hour and two 4-hour browser games plus a 4-hour follow-up, with all prompts, source and offline playable builds (Astra made the two Astra entries) | MIT code; map data ODbL |
| [Complex geometry in Lean](https://github.com/callitanything/lean-complex-geometry) | Lean 4/Mathlib library formalizing Enriques–Kodaira, Kodaira fibers, Hirzebruch–Riemann–Roch, Dolbeault/de Rham and more; GPT-6.3 Astra was the main AI assistant for the initial Lean implementation | Apache-2.0 |
| [Rank-one Hecke characters](https://github.com/JonRad2001/hecke-rank-one) | Boundary limits and weighted rigidity for rank-one Hecke characters in Lean 4 (36 modules, 529 declarations); GPT-6.3 Astra in Codex led investigation, formalization and report; does not claim H2 or GRH | Apache-2.0 |
| [Symmetric pentagons in Q³](https://github.com/JonRad2001/rational-pentagons) | Lean 4 proof that every positive odd m gives a symmetric five-point cycle in Q³ with all edges √(2m), resolving Conjecture 2 of Brouwer–Joe–Noble; GPT-6.3 Astra led proof/formalization with Opus 5.6 | Apache-2.0 |
| [Odd coplanar vector cycles](https://github.com/JonRad2001/coplanar-odd-cycles) | Minimum odd coplanar zero-sum cycles in Z³/Q³: criteria, prescribed minima, a prime formula and a composite-counterexample addendum; GPT-6.3 Astra in Codex credited for proofs and Lean supplement | Apache-2.0 |
| [FinCompliance-Bench](https://github.com/rigzin13199/FinCompliance-Bench) | HK cross-border financial-compliance red-team benchmark (Harbor 1.4 offline v1.3): GPT-6.3 Astra is the only one of 7 models to pass any hard gate (55 gated / 91 raw; n=1, non-blind) — Astra as subject, not author | MIT |
| [Leaves and Symplectic Singularities](https://github.com/tritonereid/leaves-and-symplectic-singularities) | 66-page research draft credited to Astra 6.3: Poisson varieties, group-valued moment maps, symplectic leaves and singularity criteria (10 theorems; awaiting independent review) | CC0-1.0 |
| [Steady square-free words from lists of size 5](https://github.com/RoaminS/steady-words-list5-lean4) | Lean 4 proof (46 modules, 4,744 lines) improving Theorem 6 of arXiv:2209.08507 from list size 7 to 5; GPT-6.3 Astra high authored 44 modules and the strategy | Apache-2.0 |
| [Domination game half-disproof](https://github.com/RoaminS/domination-game-half-disproof-lean4) | Lean 4 refutation of Conjecture 1.2 for arXiv:2010.14273 via a 26-vertex disconnected counterexample; GPT-6.3 Astra high found the component and proof, Gemini 4 Neon audited | Apache-2.0 |
| [You are the boss: three games made by AI in 30 minutes](https://github.com/Imaginative-Prompting/you-are-the-boss) | Same prompt, 100 agents per model, 30 minutes: Opus 5.6, GPT-6.3 Astra and Gemini 4 Neon each ship a browser boss-fight game, raw and cleaned builds included | MIT |
| [Realistic 3D Benchmark](https://github.com/HMGeek/realistic-3d-benchmark) | 8 community prompts/skills tested with GPT-6.3 Astra high on an M1 8GB Mac for the same rainy-alley Three.js scene: scores, FPS, RAM, tokens and raw HTML | MIT |
| [Windows AI Command Reliability Lab](https://github.com/xugo42/windows-ai-command-lab) | Windows command-execution study covering 10,135 historical GPT-6.3 Astra commands, 16 matched runs and DeepSeek Flash comparisons with reproducible data | MIT |

---

## Latest additions

Fifteen entries added 2027-01-02 (details in the [project library](catalog/02-projects.md)):

| Project | What it is | License |
| --- | --- | --- |
| [Opensky](https://github.com/saadkamal/opensky) | Open-source voice/text desktop agent for macOS/Windows/Linux; README says GPT-6.3 Astra in Codex wrote the app and tests and packaged all three builds; 10,318★ (backfill) | MIT |
| [Astra Games](https://github.com/niukewyw/astra-games) | Four playable games developed autonomously by GPT-6.3 Astra: Unity shooter, Unreal Engine 5.9 mech brawler and two offline Three.js games; test counts and limits published | MIT code / CC BY 4.0 assets |
| [My Advisor Uses AI](https://github.com/niukewyw/my-advisor-uses-ai) | Offline 14-day grad-school comedy comic game built by GPT-6.3 Astra: 24 events, 72 replies, 9 endings, 25,000 seeded rule runs | MIT code / CC BY 4.0 assets |
| [Ringstrain](https://github.com/MeowCata/ring-strain-calc) | SMILES ring-strain calculator with table lookup, AIMNet2 opening-reaction energies, CSV and HTML reports; repo description says fully built by GPT-6.3 Astra (Persistent, 1h20m); README silent on the model | MIT |
| [Home Loom](https://github.com/jessica-taylor/home-loom) | River 1 Base branching-continuation browser workbench; author X post says Astra 6.3 made it, README does not name the model | MIT |
| [Candy Apple Gravity](https://github.com/dotty-little-studio/candy-apple-gravity) | Three.js + Rapier interactive piece: crack a candy apple's sugar shell and send its shards into orbit; author X post names GPT-6.3 Astra while the repo credits OpenAI Codex | MIT |
| [AI Home](https://github.com/Xxxd233/AI-Home) | Multi-resident AI companion backend (v0.6.8): editable memories, budget reservations, permissioned visits and homecoming cards; README says GPT-6.3 Astra wrote the code (backfill) | Apache-2.0 |
| [Nvidium + shaders](https://github.com/defaultunknown/nvidium-shaders) | Experimental Minecraft 26.4.1 Fabric build patching Nvidium + Iris compatibility with GPT-6.3 Astra high: Iris shadows/water, Nvidium distant terrain, 192→512-block shadow extension and RTX 5080 spot FPS | LGPL-3.0 / GPL-3.0 |
| [Box KO Lab](https://github.com/kamilolczykcom/boxkolab) | 50 playable interactive 3D browser demos built in 48 hours by a local AI model with help from Opus 5.6 and Astra 6.3 (split not stated) | CC BY-SA 4.0 |
| [Leaves and Symplectic Singularities](https://github.com/tritonereid/leaves-and-symplectic-singularities) | 66-page representation-theory research draft credited to Astra 6.3 (v10, 10 theorems) with a Type A counts script; proofs await independent review (backfill) | CC0-1.0 |
| [Steady square-free words from lists of size 5](https://github.com/RoaminS/steady-words-list5-lean4) | Lean 4.36 formalization (46 P1 modules, 4,744 lines) improving arXiv:2209.08507 Theorem 6 from list size 7 to 5; GPT-6.3 Astra high authored 44 modules and the proof strategy | Apache-2.0 |
| [Domination game half-disproof](https://github.com/RoaminS/domination-game-half-disproof-lean4) | Lean 4 disproof of arXiv:2010.14273 Conjecture 1.2 via a 26-vertex disconnected counterexample; GPT-6.3 Astra high found the 13-vertex component and 512-node certificate, Gemini 4 Neon audited | Apache-2.0 |
| [You are the boss: three games made by AI in 30 minutes](https://github.com/Imaginative-Prompting/you-are-the-boss) | Same prompt, 100 agents per model, 30 minutes: Opus 5.6 / GPT-6.3 Astra / Gemini 4 Neon each ship a browser boss-fight game; raw and cleaned versions with all prompts | MIT |
| [Realistic 3D Benchmark](https://github.com/HMGeek/realistic-3d-benchmark) | 8 community prompts/skills run through GPT-6.3 Astra high on a MacBook Air M1 8GB for the same rainy-alley Three.js scene: scores, FPS, RAM, tokens and raw HTML | MIT |
| [Windows AI Command Reliability Lab](https://github.com/xugo42/windows-ai-command-lab) | Windows command-execution reliability study: 10,135 historical GPT-6.3 Astra commands, 16 matched runs, 45 DeepSeek Flash project copies, reproducible data and scripts | MIT |

Added 2027-01-01: [MX-Motion](https://github.com/DillaJS/MX-Motion) (0BSD) · [Bellweather](https://github.com/RyanBowie/bellweather) (MIT) · [Neuchâtel 3D](https://github.com/jean-bovet/neuchatel-3d) (MIT code/docs) · [Agentic Character Modeling](https://github.com/akeit0/agentic-character-modeling) (MIT-0 / CC0) · [Montréal Vice](https://github.com/fbellame/montreal-vice) (MIT-0 code) · [hournull](https://github.com/davidkny22/hournull) (Apache-2.0) · [Codex Fingerprint Guard](https://github.com/Deztal-Lite/codex-fingerprint-guard) (MIT) · [Serving round-once INT8 models with FP4 tensor cores](https://github.com/PierreGodfard/int8_in_fp4) (MIT) · [Normality of the isospectral commuting variety](https://github.com/tritonereid/type-a-isospectral-commuting-variety) (CC0-1.0) · [Testing LLMs for Physical AI](https://github.com/StephenStephen-O/testing-llms-for-physical-ai) (MIT) · [Opus 5.6 vs Astra 6.3: five browser games](https://github.com/avenoxai/opus-astra-oyunlar) (MIT code; map data ODbL) · [Complex geometry in Lean](https://github.com/callitanything/lean-complex-geometry) (Apache-2.0) · [Rank-one Hecke characters](https://github.com/JonRad2001/hecke-rank-one) (Apache-2.0) · [Symmetric pentagons in Q³](https://github.com/JonRad2001/rational-pentagons) (Apache-2.0) · [Odd coplanar vector cycles](https://github.com/JonRad2001/coplanar-odd-cycles) (Apache-2.0) · [FinCompliance-Bench](https://github.com/rigzin13199/FinCompliance-Bench) (MIT).

Added 2026-12-31: [Stillpoint](https://github.com/Scott112358/Stillpoint) (Apache-2.0) · [Minamo House](https://github.com/Sam1983Aing/minamo-house) (MIT) · [Saint Vaire](https://github.com/Sam1983Aing/saint-vaire) (MIT) · [Yingxian · 1056](https://github.com/lida408/yingxian-1056) (MIT) · [Varshavskaya](https://github.com/Rai220/varshavskaya) (MIT) · [Sonexo](https://github.com/sr3m/sonexo) (MIT) · [Pinewood 3D · Night Shift](https://github.com/Evgeny2008/Pinewood-3D-Night-Shift) (MIT) · [nearlyMac](https://github.com/laqfromchina-maker/nearlyMac) (MIT) · [The Living Shelters](https://github.com/pradeepxkapoor/the-living-shelters) (generators MIT / scenes & film not stated) · [Pure-Code Animation](https://github.com/vastxie/pure-code-animation) (MIT) · [Guitar Pro MCP Tools](https://github.com/LlmaS7/guitarpro-mcp-tools) (MIT) · [codex-please-stop-overdefending](https://github.com/kiteretsu903/codex-please-stop-overdefending) (MIT) · [Whiteboard AI Tutor](https://github.com/molly554/whiteboard-ai-tutor) (MIT).

Added 2026-12-30: [Orbit](https://github.com/ashhart/Orbit) (MIT) · [Edinburgh Through the Lens](https://github.com/w1379/Edinburgh-Through-the-Lens) (code MIT / scene & film CC BY 4.0) · [Windbell Harbour](https://github.com/river031167-alt/windbell-harbour) (MIT) · [Theaters of 1942–1944](https://github.com/ronak14p/theaters-of-1942-1944) (MIT) · [Blubber Blitz](https://github.com/asj252/blubber-blitz) (MIT) · [Moonbloom](https://github.com/ChetasLua/moonbloom) (MIT) · [intact-zero-hl](https://github.com/copula-lab/intact-zero-hl) (MIT) · [cable-car-bench](https://github.com/cderinbogaz/cable-car-bench) (MIT) · [codex-reasoning-audit](https://github.com/supermeipork/codex-reasoning-audit) (MIT) · [two-real-tasks-benchmark](https://github.com/megamen32/two-real-tasks-benchmark) (MIT).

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
