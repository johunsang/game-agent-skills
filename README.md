<div align="center">

# 🎮 Game Agent Skills

**Open-source, bilingual (English & 한국어) AI Agent Skills for game development**

[![License: MIT](https://img.shields.io/badge/License-MIT-22c55e.svg?style=flat-square)](LICENSE)
[![Built-in Skills](https://img.shields.io/badge/Built--in%20Skills-9-3b82f6.svg?style=flat-square)](#-built-in-game-agent-skills-9-original-mit-skills)
[![Curated OSS](https://img.shields.io/badge/Curated%20OSS-27-f59e0b.svg?style=flat-square)](docs/SKILLS_CATALOG.en.md)
[![Languages](https://img.shields.io/badge/Languages-EN%20%7C%20한국어-8b5cf6.svg?style=flat-square)](README.ko.md)
[![Agents](https://img.shields.io/badge/Agents-Claude%20Code%20%C2%B7%20Antigravity%20%C2%B7%20Cursor%20%C2%B7%20Codex-111827.svg?style=flat-square)](#-1-minute-quick-start)

[**English**](README.md) · [**한국어 가이드**](README.ko.md) · [**External Catalog (EN)**](docs/SKILLS_CATALOG.en.md) · [**외부 목록 (KO)**](docs/SKILLS_CATALOG.ko.md) · [**Contributing**](CONTRIBUTING.md)

</div>

---

> [!TIP]
> **What is an AI Agent Skill?**  
> A skill is a tiny folder containing a `SKILL.md` playbook (YAML frontmatter + step-by-step instructions, checklists, and QA gates). Install it once, and **Claude Code, Antigravity, Cursor, Codex, or Gemini CLI** automatically follows expert game-dev workflows whenever you ask in plain English or Korean.

```mermaid
flowchart LR
    A["💬 Plain Prompt<br/>(EN / 한국어)"] --> B["🧠 Agent Picks<br/>Matching SKILL.md"]
    B --> C["🛠️ Build & Tune<br/>(Design · Rig · Shader · UI)"]
    C --> D["🔍 Critic & QA Gate<br/>(Screenshot · Combat · License)"]
    D --> E["🚀 Ready to Ship<br/>(Build · Store Copy · NOTICE)"]
```

---

## ⚡ 1-Minute Quick Start

### 1. Install all 9 built-in game skills

```bash
npx skills add johunsang/game-agent-skills
```

Install a **single skill** only:

```bash
npx skills add johunsang/game-agent-skills --skill game-combat-feel-qa
```

Install **globally** for all projects, or copy manually:

```bash
# Option A: CLI global install
npx skills add johunsang/game-agent-skills --global

# Option B: Manual clone & copy
git clone https://github.com/johunsang/game-agent-skills.git
cp -r game-agent-skills/skills/* ~/.agents/skills/    # Shared (Antigravity / Codex / multi-agent)
# or: cp -r game-agent-skills/skills/* ~/.claude/skills/   # Claude Code
# or: cp -r game-agent-skills/skills/* ~/.cursor/skills/   # Cursor
```

### 2. Use it in plain language (no extra commands needed)

```text
Use game-design-loop to tune jump coyote time, input buffering, and a 10-minute playtest plan.
```

```text
game-license-auditor로 이 저장소에 들어가는 오픈소스, 3D 에셋, AI 모델 라이선스 검사해줘.
```

---

## 🎯 Situation Cheat Sheet (Pick in 5 Seconds)

| What you need right now | Skill to use | Copy-paste prompt |
|---|---|---|
| Core loop, controls feel sluggish, need playtest plan | [`game-design-loop`](skills/game-design-loop/SKILL.md) | `Use game-design-loop to improve jump responsiveness and design a playtest comparing two coyote-time settings.` |
| 3D/web scene looks flat and needs iterative visual polish | [`game-visual-critic-loop`](skills/game-visual-critic-loop/SKILL.md) | `Use game-visual-critic-loop to define a target look, capture screenshots, critique gaps, and iterate 3 passes.` |
| Characters need hand poses, gait cycles, BVH mocap, or hair | [`game-animation-rigging-pipeline`](skills/game-animation-rigging-pipeline/SKILL.md) | `Use game-animation-rigging-pipeline to map our character rig, animation sources, and license checks.` |
| Combat feels floaty, unreadable, or lacks impact | [`game-combat-feel-qa`](skills/game-combat-feel-qa/SKILL.md) | `Use game-combat-feel-qa to audit enemy telegraphs, hitstop, hitboxes, and build a combat QA scorecard.` |
| HUD, menus, or buttons feel generic / clunky on gamepad | [`game-ui-motion-polish`](skills/game-ui-motion-polish/SKILL.md) | `Use game-ui-motion-polish to refine menu focus navigation, easing curves, and remove generic AI UI patterns.` |
| Need Three.js/WebGL lighting, shaders, particles at 60fps | [`game-shader-webgl-effects`](skills/game-shader-webgl-effects/SKILL.md) | `Use game-shader-webgl-effects to add atmospheric fog and hit sparks while staying under our 60fps budget.` |
| Building a 2D pixel-art game, parallax, or physics scene | [`game-2d-pixel-craft`](skills/game-2d-pixel-craft/SKILL.md) | `Use game-2d-pixel-craft to enforce integer scaling, a 16-color palette, and crisp sprite loop timing.` |
| Checking if open-source assets/AI models are safe to sell | [`game-license-auditor`](skills/game-license-auditor/SKILL.md) | `Use game-license-auditor to audit every dependency, asset, and model for commercial release and draft NOTICE.` |
| Preparing Steam, App Store, or web-game launch copy & QA | [`game-release-store-kit`](skills/game-release-store-kit/SKILL.md) | `Use game-release-store-kit to audit release performance, binary checks, screenshots, and rewrite store copy without AI clichés.` |
| Looking for external OSS tools & shared skills | [External Catalog](docs/SKILLS_CATALOG.en.md) | `Browse docs/SKILLS_CATALOG.en.md for MIT/Apache-2.0 tools, shaders, mocap, and shared skills.` |

---

## 📦 Built-in Game Agent Skills (9 Original MIT Skills)

Every built-in skill is original, MIT-licensed, dependency-free, and includes **English + Korean trigger descriptions** so agents activate them in either language.

| Skill | Focus | Key Deliverables |
|---|---|---|
| [`game-design-loop`](skills/game-design-loop/SKILL.md) | Core loop, feel, difficulty, playtesting | Loop diagram, tuning variables, hypothesis-driven playtest sheet |
| [`game-visual-critic-loop`](skills/game-visual-critic-loop/SKILL.md) | Target-driven visual iteration | Reference rubric, screenshot diff critique, scored pass log |
| [`game-animation-rigging-pipeline`](skills/game-animation-rigging-pipeline/SKILL.md) | Hand poses, gait, mocap, hair | Retargeting checklist, source routing, dataset license gates |
| [`game-combat-feel-qa`](skills/game-combat-feel-qa/SKILL.md) | Readability, hitboxes, juice, QA | Telegraph timing table, hitstop/SFX pass, combat scorecard |
| [`game-ui-motion-polish`](skills/game-ui-motion-polish/SKILL.md) | HUD, menus, input focus, motion | Focus map, motion curve tokens, anti-slop UI review |
| [`game-shader-webgl-effects`](skills/game-shader-webgl-effects/SKILL.md) | WebGL/WebGPU/Three.js FX | Effect layering plan, fallback rules, 60fps budget checks |
| [`game-2d-pixel-craft`](skills/game-2d-pixel-craft/SKILL.md) | 2D pixel art & physics | Integer grid rules, palette lock, parallax & loop QA |
| [`game-license-auditor`](skills/game-license-auditor/SKILL.md) | Commercial license safety | Traffic-light audit table, blocked list, `NOTICE` draft |
| [`game-release-store-kit`](skills/game-release-store-kit/SKILL.md) | Launch QA & store assets | Perf/build checklist, trailer beat sheet, clean store copy |

---

## 🌐 Curated Open-Source Skills & Tools Catalog

We also maintain a curated, license-checked directory of **27** external open-source tools (shared AI skills, Unreal/pixel skills, 3D animation/character pipelines, web shaders, and reference-only repos):

- **English**: [`docs/SKILLS_CATALOG.en.md`](docs/SKILLS_CATALOG.en.md)
- **한국어**: [`docs/SKILLS_CATALOG.ko.md`](docs/SKILLS_CATALOG.ko.md)

Highlights include **Emil Kowalski Skills**, **Impeccable**, **no-ai-slop**, **dream-loop**, **agent-desktop**, **REA**, **MengTo/Skills**, **Unreal Engine Skills**, **pixelcore**, **Handcraft**, **Gait Motion**, **MoCapAnything V2**, **Mesh2Hair**, **Humanoit**, **charbaby**, **ThreeUI**, **Canvas UI**, **Shaders**, **Paper Shaders**, **vgpu**, and **Hairline**.

---

## 🚦 Commercial Game License Traffic-Light Guide

> [!IMPORTANT]
> Always check third-party licenses **and** bundled dataset/model terms before shipping a paid game. A repo marked `MIT` can still reference a restricted preprocessing model or dataset.

| Signal | License Type | Commercial Game Rule |
|---|---|---|
| 🟢 **Safe** | `MIT`, `Apache-2.0`, `CC0` | Safe to ship in commercial games. Keep copyright notice and license text (e.g. in `THIRD_PARTY_NOTICES.md`). |
| 🟡 **Check Conditions** | `MIT + Commons Clause`, AI models with restricted training datasets | Read the exact restriction before shipping. You usually may bundle inside a finished game, **not** resell the component/tool itself. Audit model datasets (e.g., avoid RMBG-1.4/BRIA or restricted motion packs). |
| 🔴 **Do Not Ship** | `GPL-3.0`, No License, All Rights Reserved, Unverified | Do **not** bundle code/assets into a closed commercial game. Use as conceptual reference or visual inspiration only. |

---

## 🗂 Repository Structure

```text
game-agent-skills/
├── README.md                              # English guide (this file)
├── README.ko.md                           # 한국어 가이드
├── CONTRIBUTING.md                        # Bilingual contribution rules
├── LICENSE                                # MIT License
├── docs/
│   ├── SKILLS_CATALOG.en.md               # Curated external OSS catalog (EN)
│   └── SKILLS_CATALOG.ko.md               # 큐레이션 외부 오픈소스 목록 (KO)
├── scripts/
│   └── validate_skills.py                 # Frontmatter, links, privacy & catalog checks
└── skills/
    ├── game-design-loop/SKILL.md
    ├── game-visual-critic-loop/SKILL.md
    ├── game-animation-rigging-pipeline/SKILL.md
    ├── game-combat-feel-qa/SKILL.md
    ├── game-ui-motion-polish/SKILL.md
    ├── game-shader-webgl-effects/SKILL.md
    ├── game-2d-pixel-craft/SKILL.md
    ├── game-license-auditor/SKILL.md
    └── game-release-store-kit/SKILL.md
```

---

## 🛠 Contributing & Validation

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for guidelines on adding new bilingual skills or catalog entries. Before opening a PR, run:

```bash
python3 scripts/validate_skills.py
```

## License

All original skills, docs, and scripts in this repository are released under the [MIT License](LICENSE). Third-party projects linked in `docs/` remain under their respective licenses.
