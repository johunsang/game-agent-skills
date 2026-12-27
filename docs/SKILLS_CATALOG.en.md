# Curated Open-Source Skills & Game Dev Tools Catalog (46 Repos)

[English](SKILLS_CATALOG.en.md) | [한국어](SKILLS_CATALOG.ko.md) | [← Back to README](../README.md)

A license-checked directory of **46** public AI agent skills, engines, animation/3D pipelines, web shaders, and reference-only repos for game developers.  
Last checked against GitHub: **2026-12-28**.

> **License Signal Legend**  
> - 🟢 **Safe**: `MIT`, `Apache-2.0`, `BSD-2-Clause`, `BSD-3-Clause`, `CC0` — safe for commercial games (keep copyright notice and license text).  
> - 🟡 **Check Conditions**: `MIT + Commons Clause` or AI models/datasets with separate restrictions — verify before shipping.  
> - 🔴 **Do Not Ship**: `GPL-3.0`, no license, all rights reserved, or unverified — inspiration/reference only.

---

## 1. Core Shared AI Agent Skills (6)

- **[emilkowalski/skills](https://github.com/emilkowalski/skills)** (🟢 `MIT`) — UI motion, button feedback, popover transitions, and animation review. Install: `npx skills@latest add emilkowalski/skills`
- **[pbakaus/impeccable](https://github.com/pbakaus/impeccable)** (🟢 `Apache-2.0`) — Generic AI design detector & frontend polish ([site](https://impeccable.style)). Install: `npx skills add pbakaus/impeccable`
- **[petergyang/no-ai-slop](https://github.com/petergyang/no-ai-slop)** (🟢 `MIT`) — Removes 20+ cliché AI writing patterns. Install: `npx skills add petergyang/no-ai-slop --skill no-ai-slop --global --yes`
- **[achimala/dream-loop](https://github.com/achimala/dream-loop)** (🟢 `MIT`) — Closed-loop target image → build → critic screenshot iteration. Install: `npx -y skills add achimala/dream-loop`
- **[vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop)** (🟢 `Apache-2.0`) — Accessibility-tree native desktop app automation. Install: `npx skills add vercel-labs/agent-desktop`
- **[morluto/rea](https://github.com/morluto/rea)** (🟢 `MIT`) — Reverse-engineer shipped binaries, Electron/JS packages, and runtime bugs.

---

## 2. Game · Engine · Video · Cloud AI Skills (6)

| Name | License | Link | What it does |
|---|---|---|---|
| **MengTo/Skills** | 🟢 `MIT` | https://github.com/MengTo/Skills | Playbooks for combat, realistic interiors, seasons, landing & 3D (`npx skills add mengto/skills`) |
| **Unreal Engine Skills** | 🟢 `MIT` | https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin | Official Epic Games Claude Code plugin for Unreal Editor |
| **pixelcore** | 🟢 `MIT` | https://github.com/xikhar/pixelcore | Bundled WebGL2 pixel-art engine + AI skill (`npx skills add xikhar/pixelcore -g`) |
| **HyperFrames** | 🟢 `Apache-2.0` | https://github.com/heygen-com/hyperframes | HTML-to-video rendering for trailers, captions, and motion graphics |
| **Cloudflare Skills** | 🟢 `Apache-2.0` | https://github.com/cloudflare/skills | Official agent skills for Workers, Durable Objects, D1, R2 & Sandbox |
| **Chrome DevTools MCP** | 🟢 `BSD-3-Clause` | https://github.com/ChromeDevTools/chrome-devtools-mcp | MCP tooling for web performance, LCP, accessibility & memory leaks |

---

## 3. Open-Source 3D Assets, Animation & Character Pipelines (6)

| Name | License | Link | Best Game Use Case & Notes |
|---|---|---|---|
| **Handcraft** | 🟢 `MIT` | https://github.com/kevintngo/handcraft | 64 dual-hand poses (UE, Blender, glTF) — tools, doors, ropes, crates |
| **Gait Motion** | 🟢 `MIT` | https://github.com/na-bey/gait-motion | Procedural walk, jog, and transition motion curves (Python) |
| **MoCapAnything V2** | 🟡 `MIT` *(caveats)* | https://github.com/phongdaot/MocapAnything | Video → retargeted BVH. **Avoid `RMBG-1.4` & Truebones; re-verify commercial clearance** |
| **Mesh2Hair** | 🟢 `MIT` | https://github.com/vibegameengine/mesh-2-hair | Converts block/volume hair meshes into hair strands |
| **Humanoit** | 🟢 `MIT` | https://github.com/azakhary/humanoit | Character sculpting, strand hair & clothing editor |
| **charbaby** | 🟢 `MIT` *(base `CC0`)* | https://github.com/directed-games/charbaby | Multi-photo rigged photoreal characters (WIP; test carefully) |

---

## 4. Web Shaders, 3D, Physics & Motion Libraries (14)

| Name | License | Link | What it provides |
|---|---|---|---|
| **ThreeUI** | 🟢 `MIT` | https://github.com/MengTo/threeui | 3D web UI components & demos |
| **Canvas UI** | 🟡 `MIT + Commons Clause` | https://github.com/DavidHDev/canvas-ui | Shatter/peel shaders over real DOM (OK in finished games; no standalone resale) |
| **Shaders** | 🟢 `MIT` | https://github.com/shader-effects-inc/shaders | 200+ pattern, glass, metal & light shader components |
| **Paper Shaders** | 🟢 `Apache-2.0` | https://github.com/paper-design/shaders | Zero-dependency lightweight background shaders |
| **vgpu** | 🟢 `MIT` | https://github.com/vercel-labs/vgpu | Runs shared GPU graphics code on browser & server |
| **Hairline** | 🟢 `MIT` | https://github.com/lucasmarkes/hairline | Pointer-reactive line-art canvas visuals |
| **Three.js** | 🟢 `MIT` | https://github.com/mrdoob/three.js | JavaScript 3D / WebGL / WebGPU library |
| **React Three Fiber** | 🟢 `MIT` | https://github.com/pmndrs/react-three-fiber | React renderer for Three.js |
| **Drei** | 🟢 `MIT` | https://github.com/pmndrs/drei | Essential helpers for React Three Fiber |
| **Matter.js** | 🟢 `MIT` | https://github.com/liabru/matter-js | 2D rigid-body physics engine |
| **Lenis** | 🟢 `MIT` | https://github.com/darkroomengineering/lenis | Smooth scroll engine for showcases |
| **cobe** | 🟢 `MIT` | https://github.com/shuding/cobe | Lightweight WebGL globe visualization |
| **globe.gl** | 🟢 `MIT` | https://github.com/vasturiano/globe.gl | Three.js 3D globe data layers |
| **Vanta.js** | 🟢 `MIT` | https://github.com/tengbao/vanta | Animated WebGL background effects |

---

## 5. Open-Source Game Engines & Multiplayer Servers (8)

| Name | License | Link | What it provides |
|---|---|---|---|
| **Godot** | 🟢 `MIT` | https://github.com/godotengine/godot | Full-featured open-source 2D/3D game engine |
| **Bevy** | 🟢 `Apache-2.0` / `MIT` | https://github.com/bevyengine/bevy | Data-driven Rust ECS game engine |
| **Phaser** | 🟢 `MIT` | https://github.com/phaserjs/phaser | HTML5 2D web game framework |
| **PixiJS** | 🟢 `MIT` | https://github.com/pixijs/pixijs | High-performance 2D WebGL/WebGPU renderer |
| **Babylon.js** | 🟢 `Apache-2.0` | https://github.com/BabylonJS/Babylon.js | 3D web game & rendering engine |
| **Colyseus** | 🟢 `MIT` | https://github.com/colyseus/colyseus | Authoritative multiplayer game server (TS/Node) |
| **Excalibur** | 🟢 `BSD-2-Clause` | https://github.com/excaliburjs/Excalibur | TypeScript 2D game engine |
| **KAPLAY** | 🟢 `MIT` | https://github.com/kaplayjs/kaplay | Lightweight JS/TS 2D game library |

---

## 6. Reference-Only / Do Not Ship in Commercial Games (6)

| Name | Status | Link | Reason |
|---|---|---|---|
| **Conceptual Smooth Rigging** | 🔴 No License | https://github.com/gokayfem/conceptual-smooth-rigging | Concept reference only — do not copy code |
| **Scenario for Blender** | 🔴 `GPL-3.0` + Paid | https://github.com/scenario-labs/blender-plugin | Copyleft plus account & paid credits required |
| **Kage** | 🔴 No License | https://github.com/MengTo/kage | Viewing/inspiration only |
| **Towers** | 🔴 No Reuse Rights | https://github.com/MengTo/towers | Explicitly disallows reuse |
| **Sublevel Studio** | 🔴 No Reuse Rights | https://github.com/MengTo/sublevel-studio | Explicitly disallows reuse |
| **Motion Lab** | 🔴 Unverified License | https://patch.gg/blendi/motion-lab | License text could not be verified |

---

## 7. Star Snapshot (Selected, Checked 2026-12-28)

| Repository | Stars | License |
|---|---:|---|
| `mrdoob/three.js` | 123,032 | `MIT` |
| `godotengine/godot` | 123,011 | `MIT` |
| `heygen-com/hyperframes` | 115,016 | `Apache-2.0` |
| `emilkowalski/skills` | 68,706 | `MIT` |
| `ChromeDevTools/chrome-devtools-mcp` | 64,859 | `BSD-3-Clause` |
| `bevyengine/bevy` | 50,909 | `Apache-2.0` / `MIT` |
| `pixijs/pixijs` | 49,365 | `MIT` |
| `phaserjs/phaser` | 41,202 | `MIT` |
| `pmndrs/react-three-fiber` | 34,724 | `MIT` |
| `vercel-labs/agent-desktop` | 29,655 | `Apache-2.0` |
| `BabylonJS/Babylon.js` | 26,836 | `Apache-2.0` |
| `liabru/matter-js` | 18,846 | `MIT` |
| `darkroomengineering/lenis` | 18,056 | `MIT` |
| `petergyang/no-ai-slop` | 14,434 | `MIT` |
| `MengTo/Skills` | 14,351 | `MIT` |
| `pmndrs/drei` | 10,368 | `MIT` |
| `azakhary/humanoit` | 8,241 | `MIT` |
| `colyseus/colyseus` | 7,732 | `MIT` |
| `tengbao/vanta` | 7,636 | `MIT` |
| `shader-effects-inc/shaders` | 6,296 | `MIT` |
| `shuding/cobe` | 6,163 | `MIT` |
| `paper-design/shaders` | 4,303 | `Apache-2.0` |
| `xikhar/pixelcore` | 3,803 | `MIT` |
| `cloudflare/skills` | 3,800 | `Apache-2.0` |
| `vasturiano/globe.gl` | 3,282 | `MIT` |
| `vercel-labs/vgpu` | 2,990 | `MIT` |
| `achimala/dream-loop` | 2,908 | `MIT` |
| `excaliburjs/Excalibur` | 2,402 | `BSD-2-Clause` |
| `EpicGames/unreal-engine-skills-for-claude-code-plugin` | 2,270 | `MIT` |
| `kaplayjs/kaplay` | 1,862 | `MIT` |
| `vibegameengine/mesh-2-hair` | 605 | `MIT` |
| `phongdaot/MocapAnything` | 560 | `MIT` *(caveats)* |
| `kevintngo/handcraft` | 534 | `MIT` |
| `directed-games/charbaby` | 432 | `MIT` *(base `CC0`)* |
| `na-bey/gait-motion` | 229 | `MIT` |
