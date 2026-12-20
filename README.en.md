# Astra Lab

**A curated index of things built with GPT‑6.3 Astra** — projects, reusable briefs, toolchains, and acceptance checks. Bilingual: [中文主入口](README.md).

> Updated 2026-12-20 · 39 entries (24 builds + 10 tools and infrastructure + 5 research and tests) · 5 brief templates · every entry sourced

GPT‑6.3 Astra shipped **2026-12-11** in ChatGPT, Codex and the API (`gpt-6.3-astra`). This is not a news feed. It collects **samples you can hand back to the model**: what got built, with what stack, briefed how, and how "done" was judged.

---

## Five things worth knowing

1. **The real jump is that it verifies its own work.** In Persistent mode it can spend hours on one goal — play-testing levels, re-rendering lighting, running tests and fixing. The more your goal looks like an acceptance test, the more you get out of it.
2. **Audio and video are now native input.** No transcription step first: it reads tone shifts, overlapping speakers, frame-by-frame motion, and matches what it hears to what it sees. Dubbing alignment and 3D reconstruction from broadcast footage become practical.
3. **Web and visual design improved most visibly.** In an official blind test of 855 web briefs, reviewers preferred the new model's design roughly **4 times out of 5**.
4. **Your ceiling is your acceptance criteria.** "Make a game" gets you a demo. "All 28 test runs must finish" gets you a course that actually works.
5. **Quota is the real constraint.** Plus/Pro/Business get **3× usage**, the API is **25% faster** at the same per-token price — and heavy users have drained a 5-hour pool before lunch.

---

## Four ways in

| You want to build | Start with | Typical output |
| --- | --- | --- |
| A page, a small tool, an internal judging surface | [Brief C](catalog/03-briefs.md) + [Toolchain](catalog/04-toolchain.md) | single-file HTML, deployed site |
| A browser game or 3D scene | [Projects · games](catalog/02-projects.md) + Persistent mode | Three.js game, interactive 3D replay |
| Video, animation, narration | [Projects · A/V](catalog/02-projects.md) + native A/V input | animation, lip/timing alignment, re-edits |
| Hardware or physical prototypes | [Brief E](catalog/03-briefs.md) | enclosure/PCB/firmware prototype (human review still required) |
| Making the model itself easier to use: shell, orchestration, plumbing, verification | [Tools and infrastructure · group F](catalog/02-projects.md#f-给模型做的工具与基建不是产出是让别人用上它的东西) | harness config, multi-agent topology, self-hosted gateway, attribution tool |

---

## Contents

- [01 · What the model actually does](catalog/01-official.md)
- [02 · Project library](catalog/02-projects.md) — 39 entries: 24 builds + 10 tools and infrastructure + 5 research and tests, grouped by output type
- [03 · Brief templates](catalog/03-briefs.md) — five copy-paste briefs with acceptance checks
- [04 · Toolchain](catalog/04-toolchain.md) — Codex, MCP, stacks, deployment
- [05 · Quota and cost](catalog/05-cost.md) — official numbers vs community measurements
- [Sources](sources.md) — every URL, date and evidence level

---

## Worked example

Will Francis wanted to test YouTube titles and thumbnails. Instead of asking for "10 titles", he handed over **the step after the titles**: put the candidates into a fake YouTube feed next to real competitors and pick by "would I click this?".

The model built **MeTube** — an unrequested judging surface with shuffling, per-item swaps, and saved picks. He never asked for a tool and never wrote "build me tools" into custom instructions.

That pattern — *infer the real intent, build the judging surface first* — recurs throughout the project library. Which is why a good brief states what you will do **after** you get the result.

---

## What gets in

**In:** working output (link/video/repo) · model version labelled (6.3 vs 6.x kept separate) · author and date · stack or brief noted · something reusable.

**Out:** benchmark screenshots · unverifiable claims · "it's insane" reposts · dead links.

If a case only has a demo video and no working URL, it is labelled `video`, never `playable`.

**Authors are told when they are indexed**: each new entry comes with a correction issue in the author's own repo — what we wrote, where the numbers came from (unreproduced by default), and an offer to reword or remove it.

## Cadence

Weekly scan: run `python3 scripts/find-candidates.py` (wide searches → dedupe → drop entries already in the catalog and categories this index does not carry → sort by stars), then review by hand before anything is added.

## Contributing

Open an issue or PR with: output link, model version, author, date, and one line on what it solves. Missing fields get sent back — we don't guess.

## License

Text is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Third-party projects, screenshots and videos remain the property of their authors; this repo only indexes and summarises.
