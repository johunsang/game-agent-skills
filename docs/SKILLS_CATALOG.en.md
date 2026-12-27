# Curated Open-Source Skills & Game Dev Tools Catalog

[English](SKILLS_CATALOG.en.md) | [한국어](SKILLS_CATALOG.ko.md) | [← Back to README](../README.md)

A license-checked directory of public AI agent skills, animation/3D pipelines, web shaders, and reference-only repos for game developers.  
Last checked against GitHub: **2026-12-28**.

> **License Signal Legend**  
> - 🟢 **Safe**: `MIT`, `Apache-2.0`, `CC0` — safe for commercial games (keep copyright notice and license text).  
> - 🟡 **Check Conditions**: `MIT + Commons Clause` or AI models/datasets with separate restrictions — verify before shipping.  
> - 🔴 **Do Not Ship**: `GPL-3.0`, no license, all rights reserved, or unverified — inspiration/reference only.

---

## 1. Core Shared AI Agent Skills (6)

These skills work across any game, web app, or documentation project.

### 1.1 Emil Kowalski Skills
- **Status / License**: 🟢 `MIT`
- **Link**: https://github.com/emilkowalski/skills
- **Best for**: Natural UI animations, button feedback, popover transitions, and motion review (incl. React/Expo).
- **Install**:
  ```bash
  npx skills@latest add emilkowalski/skills
  # Single skill:
  # npx skills add https://github.com/emilkowalski/skills --skill emil-design-eng
  ```
- **Copy-paste prompt**: `Review the animations in this menu component using review-animations and return a Before / After / Why table.`

### 1.2 Impeccable
- **Status / License**: 🟢 `Apache-2.0`
- **Link**: https://github.com/pbakaus/impeccable · [Website](https://impeccable.style)
- **Best for**: Spotting and fixing generic AI-looking frontend designs (typography, palette, spacing, hierarchy).
- **Install**:
  ```bash
  npx skills add pbakaus/impeccable
  # or: npx impeccable install
  ```
- **Copy-paste prompt**: `/impeccable init` → `/impeccable critique the landing page` → `/impeccable polish settings`

### 1.3 no-ai-slop
- **Status / License**: 🟢 `MIT`
- **Link**: https://github.com/petergyang/no-ai-slop
- **Best for**: Removing 20+ cliché AI writing patterns from store pages, devlogs, and docs without flattening your voice.
- **Install**:
  ```bash
  npx skills add petergyang/no-ai-slop --skill no-ai-slop --global --yes
  ```
- **Copy-paste prompt**: `/no-ai-slop (paste your draft)` · Non-destructive check: `/no-ai-slop is this slop? (paste your draft)`

### 1.4 dream-loop
- **Status / License**: 🟢 `MIT` *(note: target image generation uses an external API key if configured)*
- **Link**: https://github.com/achimala/dream-loop
- **Best for**: Closed-loop visual iteration — generate a target screenshot, build the scene, run a critic agent to compare screenshots, and repeat.
- **Install**:
  ```bash
  npx -y skills add achimala/dream-loop
  ```
- **Copy-paste prompt**: `Build an isometric fantasy shrine scene in Three.js using dream-loop to iterate until the critic approves.`

### 1.5 agent-desktop
- **Status / License**: 🟢 `Apache-2.0`
- **Link**: https://github.com/vercel-labs/agent-desktop
- **Best for**: Operating native desktop apps (macOS/Windows/Linux) via accessibility trees — ideal for testing builds, editors, or launchers.
- **Install**: Follow repository instructions for CLI + skill setup (`npx skills add vercel-labs/agent-desktop`).
- **Copy-paste prompt**: `Use agent-desktop to snapshot the app window, click the Export button, and verify the dialog opened.`

### 1.6 REA (`reverse-engineer-anything`)
- **Status / License**: 🟢 `MIT`
- **Link**: https://github.com/morluto/rea
- **Best for**: Investigating shipped binaries, Electron/JS packages, or runtime behavior to diagnose bugs and crashes.
- **Install**: Skill + optional MCP server (`npx -y rea-agents doctor --client <client>`).
- **Copy-paste prompt**: `Use REA to inspect this packaged build and explain why the startup crash happens.`

---

## 2. Game & Creative Specialized Agent Skills (3)

| Name | License | Link | What it does & install |
|---|---|---|---|
| **MengTo/Skills** | 🟢 `MIT` | https://github.com/MengTo/Skills | Large collection of AI playbooks (realistic interiors, combat choreography, seasons, farming, audio, landing pages, Three.js). Install: `npx skills add mengto/skills` (or `--skill <name>`). |
| **Unreal Engine Skills** | 🟢 `MIT` | https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin | Official Epic Games plugin letting Claude Code operate Unreal Editor for placement, materials, and VFX workflows. |
| **pixelcore** | 🟢 `MIT` | https://github.com/xikhar/pixelcore | Skill teaching AI agents to build lit, layered pixel-art games, animations, and loops with a bundled WebGL2 engine. Install: `npx skills add xikhar/pixelcore -g`. |

---

## 3. Open-Source 3D Assets, Animation & Character Pipelines (6)

| Name | License | Link | Best Game Use Case & Notes |
|---|---|---|---|
| **Handcraft** | 🟢 `MIT` | https://github.com/kevintngo/handcraft · [Demo](https://kevintngo.github.io/handcraft/) | 64 dual-hand poses (Unreal, Blender, glTF) — gripping axes, door handles, drawers, ropes, carrying crates. |
| **Gait Motion** | 🟢 `MIT` | https://github.com/na-bey/gait-motion | Python sample generating procedural walk, jog, and transition motion curves (foot roll, pelvis height). Great for enemy/NPC locomotion tuning. |
| **MoCapAnything V2** | 🟡 `MIT` *(dataset caveats)* | https://github.com/phongdaot/MocapAnything · [Demo](https://huggingface.co/spaces/kehong/MoCapAnythingV2) | Extracts motion from a single video and exports retargeted BVH. **Check caveats below before commercial use.** |
| **Mesh2Hair** | 🟢 `MIT` | https://github.com/vibegameengine/mesh-2-hair | Converts block/volume hair meshes into hair strands for close-up hero/NPC characters. |
| **Humanoit** | 🟢 `MIT` | https://github.com/azakhary/humanoit · [App](https://humanoit.dev/) | Character editor for face/body sculpting, strand hair, and clothing variations to expand NPC/enemy diversity. |
| **charbaby** | 🟢 `MIT` *(base body `CC0`)* | https://github.com/directed-games/charbaby | Generates rigged photoreal characters from multiple photos (Unreal export). Author notes it is still in development and not yet passed human-eye QA — test carefully. |

> **MoCapAnything V2 Commercial Caveats**  
> - Do **not** use the background-removal model `RMBG-1.4` (governed by separate BRIA terms).  
> - Do **not** use Truebones animal motion data (separate Truebones terms).  
> - Although the code and released weights carry an MIT license, the author notes Truebones data was involved in animal motion training — re-verify commercial clearance before shipping derived models/data in a paid game.

---

## 4. Web Game UI, Shaders & Graphics Libraries (7)

| Name | License | Link | What it provides |
|---|---|---|---|
| **ThreeUI** | 🟢 `MIT` | https://github.com/MengTo/threeui · [Site](https://threeui.com) | 3D web UI components and demos for Three.js sites and web games. |
| **Canvas UI** | 🟡 `MIT + Commons Clause` | https://github.com/DavidHDev/canvas-ui · [Site](https://canvasui.dev) | Shatter/peel shader effects over real DOM buttons and text. **Allowed inside finished products/games; cannot resell the UI component itself.** |
| **Shaders** | 🟢 `MIT` | https://github.com/shader-effects-inc/shaders | 200+ ready-made pattern, glass, metal, and lighting effect components. |
| **Paper Shaders** | 🟢 `Apache-2.0` | https://github.com/paper-design/shaders · [Site](https://shaders.paper.design) | Zero-dependency, lightweight background shader effects. |
| **vgpu** | 🟢 `MIT` | https://github.com/vercel-labs/vgpu | Runs the same GPU graphics code in both browser and server environments. |
| **Hairline** | 🟢 `MIT` | https://github.com/lucasmarkes/hairline · [Site](https://hairline.lucasmarkes.com) | Pointer-reactive line-art canvas visuals. |
| **pixelcore** | 🟢 `MIT` | https://github.com/xikhar/pixelcore | Bundled WebGL2 pixel-art engine + AI skill (also listed in Section 2). |

---

## 5. Reference-Only / Do Not Ship in Commercial Games (6)

| Name | Status | Link | Reason |
|---|---|---|---|
| **Conceptual Smooth Rigging** | 🔴 No License | https://github.com/gokayfem/conceptual-smooth-rigging | No license stated — study rigging/joint-check concepts only; do not copy code. |
| **Scenario for Blender** | 🔴 `GPL-3.0` + Paid | https://github.com/scenario-labs/blender-plugin | GPL-3.0 copyleft plus account and paid credits required. |
| **Kage** | 🔴 No License | https://github.com/MengTo/kage · [Demo](https://mengto.github.io/kage/) | No license stated — viewing/inspiration only. |
| **Towers** | 🔴 No Reuse Rights | https://github.com/MengTo/towers · [Demo](https://mengto.github.io/towers) | Repository explicitly states no permission to reuse. |
| **Sublevel Studio** | 🔴 No Reuse Rights | https://github.com/MengTo/sublevel-studio · [Demo](https://mengto.github.io/sublevel-studio) | Repository explicitly states no permission to reuse. |
| **Motion Lab** | 🔴 Unverified License | https://patch.gg/blendi/motion-lab | License text could not be verified — use MoCapAnything V2 (with caveats) instead. |

*No public repository found at check time:* [Stageshow](https://benji.org/stageshow), [Sumiro](https://xikhar.github.io/sumiro).

---

## 6. Popularity Snapshot (Checked 2026-12-28)

| Repository | Stars | Last Updated |
|---|---:|---|
| `emilkowalski/skills` | 68,706 | 2026-12-27 |
| `vercel-labs/agent-desktop` | 29,655 | 2026-12-23 |
| `petergyang/no-ai-slop` | 14,434 | 2026-12-25 |
| `MengTo/Skills` | 14,351 | 2026-12-21 |
| `azakhary/humanoit` | 8,241 | 2026-12-27 |
| `shader-effects-inc/shaders` | 6,296 | 2026-12-25 |
| `paper-design/shaders` | 4,303 | 2026-12-18 |
| `xikhar/pixelcore` | 3,803 | 2026-12-27 |
| `vercel-labs/vgpu` | 2,990 | 2026-12-24 |
| `achimala/dream-loop` | 2,908 | 2026-12-02 |
| `EpicGames/unreal-engine-skills-for-claude-code-plugin` | 2,270 | 2026-10-27 |
| `scenario-labs/blender-plugin` | 2,114 | 2026-12-27 |
| `MengTo/kage` | 1,830 | 2026-08-09 |
| `vibegameengine/mesh-2-hair` | 605 | 2026-12-23 |
| `phongdaot/MocapAnything` | 560 | 2026-09-04 |
| `kevintngo/handcraft` | 534 | 2026-12-17 |
| `directed-games/charbaby` | 432 | 2026-12-20 |
| `gokayfem/conceptual-smooth-rigging` | 257 | 2026-12-25 |
| `na-bey/gait-motion` | 229 | 2026-12-23 |
| `MengTo/towers` | 150 | 2026-08-11 |
| `MengTo/sublevel-studio` | 72 | 2026-09-03 |
