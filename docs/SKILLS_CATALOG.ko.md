# 외부 오픈소스 스킬 & 게임 개발 도구 상세 카탈로그 (46종)

[English](SKILLS_CATALOG.en.md) | [한국어](SKILLS_CATALOG.ko.md) | [← README로 돌아가기](../README.ko.md)

라이선스·용도·설치법을 직접 확인해 묶은 **46개 공개 저장소** 전체 목록입니다.  
GitHub 확인일: **2026-12-28**.

> **라이선스 신호등**  
> - 🟢 **사용 가능**: `MIT`, `Apache-2.0`, `BSD-2-Clause`, `BSD-3-Clause`, `CC0` — 상업 게임 사용 가능 (저작권 표시·원문 보관)  
> - 🟡 **조건 확인**: `MIT + Commons Clause` 또는 학습 데이터 별도 조건 AI 모델 — 배포 전 세부 조건 확인  
> - 🔴 **넣지 말 것**: `GPL-3.0`, 사용권 없음, 재사용 금지, 미확인 — 구경·참고 전용

---

## 1. 공용 AI 에이전트 스킬 (6종)

- **[emilkowalski/skills](https://github.com/emilkowalski/skills)** (🟢 `MIT`) — UI 모션·버튼 피드백·애니메이션 검수. 설치: `npx skills@latest add emilkowalski/skills`
- **[pbakaus/impeccable](https://github.com/pbakaus/impeccable)** (🟢 `Apache-2.0`) — AI 티 나는 프론트엔드 디자인 감사·개선([웹](https://impeccable.style)). 설치: `npx skills add pbakaus/impeccable`
- **[petergyang/no-ai-slop](https://github.com/petergyang/no-ai-slop)** (🟢 `MIT`) — AI 글 버릇 20여 패턴 제거. 설치: `npx skills add petergyang/no-ai-slop --skill no-ai-slop --global --yes`
- **[achimala/dream-loop](https://github.com/achimala/dream-loop)** (🟢 `MIT`) — 목표 시안 → 구현 → 비평 스크린샷 반복 루프. 설치: `npx -y skills add achimala/dream-loop`
- **[vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop)** (🟢 `Apache-2.0`) — 접근성 트리 기반 네이티브 데스크톱 앱 제어. 설치: `npx skills add vercel-labs/agent-desktop`
- **[morluto/rea](https://github.com/morluto/rea)** (🟢 `MIT`) — 배포된 실행 파일·Electron/JS 패키지 역분석 및 버그 진단.

---

## 2. 게임 · 엔진 · 영상 · 클라우드 AI 스킬 (6종)

| 이름 | 사용권 | 링크 | 설명 |
|---|---|---|---|
| **MengTo/Skills** | 🟢 `MIT` | https://github.com/MengTo/Skills | 전투·실사 실내·사계절·랜딩·3D 작업 설명서 모음 (`npx skills add mengto/skills`) |
| **Unreal Engine Skills** | 🟢 `MIT` | https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin | 에픽게임즈 공식 Claude Code 언리얼 편집기 플러그인 |
| **pixelcore** | 🟢 `MIT` | https://github.com/xikhar/pixelcore | 내장 WebGL2 도트 엔진 + AI 스킬 (`npx skills add xikhar/pixelcore -g`) |
| **HyperFrames** | 🟢 `Apache-2.0` | https://github.com/heygen-com/hyperframes | HTML을 영상·트레일러·자막·모션 그래픽으로 렌더링 |
| **Cloudflare Skills** | 🟢 `Apache-2.0` | https://github.com/cloudflare/skills | Workers·Durable Objects·D1·R2·Sandbox 공식 에이전트 스킬 |
| **Chrome DevTools MCP** | 🟢 `BSD-3-Clause` | https://github.com/ChromeDevTools/chrome-devtools-mcp | 성능·LCP·접근성·메모리 누수 디버깅 MCP 도구 |

---

## 3. 상업 게임용 3D 에셋 · 동작 · 인물 파이프라인 (6종)

| 이름 | 사용권 | 링크 | 활용처 및 주의점 |
|---|---|---|---|
| **Handcraft** | 🟢 `MIT` | https://github.com/kevintngo/handcraft | 양손 동작 64개(언리얼·블렌더·glTF) — 도구·문·밧줄·상자 |
| **Gait Motion** | 🟢 `MIT` | https://github.com/na-bey/gait-motion | 걷기·뛰기·전환 곡선 생성 파이썬 견본 |
| **MoCapAnything V2** | 🟡 `MIT` *(데이터 주의)* | https://github.com/phongdaot/MocapAnything | 영상 1개 → BVH 모캡. **`RMBG-1.4`·Truebones 제외, 출시 전 상업 조건 재확인** |
| **Mesh2Hair** | 🟢 `MIT` | https://github.com/vibegameengine/mesh-2-hair | 덩어리 머리 모양을 머리카락 가닥으로 변환 |
| **Humanoit** | 🟢 `MIT` | https://github.com/azakhary/humanoit | 얼굴·몸·가닥 머리·옷 인물 편집기 |
| **charbaby** | 🟢 `MIT` *(기본 몸 `CC0`)* | https://github.com/directed-games/charbaby | 사진 여러 장으로 뼈대 있는 실사 인물 생성(개발 중, 눈 검사 필수) |

---

## 4. 웹 셰이더 · 3D · 물리 · 모션 라이브러리 (14종)

| 이름 | 사용권 | 링크 | 내용 |
|---|---|---|---|
| **ThreeUI** | 🟢 `MIT` | https://github.com/MengTo/threeui | 3D 웹 UI 부품과 데모 모음 |
| **Canvas UI** | 🟡 `MIT + Commons Clause` | https://github.com/DavidHDev/canvas-ui | 버튼·글자 위 유리 깨짐/종이 벗겨짐(완성 게임 사용 가능, 부품 판매 불가) |
| **Shaders** | 🟢 `MIT` | https://github.com/shader-effects-inc/shaders | 무늬·유리·금속·빛 셰이더 부품 200여 개 |
| **Paper Shaders** | 🟢 `Apache-2.0` | https://github.com/paper-design/shaders | 의존성 없는 가벼운 배경 셰이더 |
| **vgpu** | 🟢 `MIT` | https://github.com/vercel-labs/vgpu | 브라우저·서버 공용 GPU 그래픽 코드 실행 |
| **Hairline** | 🟢 `MIT` | https://github.com/lucasmarkes/hairline | 마우스 반응형 선 그림 캔버스 |
| **Three.js** | 🟢 `MIT` | https://github.com/mrdoob/three.js | 웹 3D / WebGL / WebGPU 대표 표준 라이브러리 |
| **React Three Fiber** | 🟢 `MIT` | https://github.com/pmndrs/react-three-fiber | React용 Three.js 렌더러 |
| **Drei** | 🟢 `MIT` | https://github.com/pmndrs/drei | React Three Fiber 실전 헬퍼 모음 |
| **Matter.js** | 🟢 `MIT` | https://github.com/liabru/matter-js | 웹용 2D 강체 물리 엔진 |
| **Lenis** | 🟢 `MIT` | https://github.com/darkroomengineering/lenis | 인터랙티브 쇼케이스용 부드러운 스크롤 엔진 |
| **cobe** | 🟢 `MIT` | https://github.com/shuding/cobe | 초경량 WebGL 지구본 시각화 |
| **globe.gl** | 🟢 `MIT` | https://github.com/vasturiano/globe.gl | Three.js 기반 3D 지구본 데이터 레이어 |
| **Vanta.js** | 🟢 `MIT` | https://github.com/tengbao/vanta | 애니메이션 WebGL 배경 효과 |

---

## 5. 오픈소스 게임 엔진 & 멀티플레이 서버 (8종)

| 이름 | 사용권 | 링크 | 내용 |
|---|---|---|---|
| **Godot** | 🟢 `MIT` | https://github.com/godotengine/godot | 대표적인 오픈소스 2D/3D 게임 엔진 |
| **Bevy** | 🟢 `Apache-2.0` / `MIT` | https://github.com/bevyengine/bevy | Rust 기반 데이터 지향 ECS 게임 엔진 |
| **Phaser** | 🟢 `MIT` | https://github.com/phaserjs/phaser | HTML5 2D 웹게임 프레임워크 |
| **PixiJS** | 🟢 `MIT` | https://github.com/pixijs/pixijs | 고성능 2D WebGL/WebGPU 렌더러 |
| **Babylon.js** | 🟢 `Apache-2.0` | https://github.com/BabylonJS/Babylon.js | 강력한 3D 웹게임·렌더링 엔진 |
| **Colyseus** | 🟢 `MIT` | https://github.com/colyseus/colyseus | Node.js/TypeScript 권한 서버 멀티플레이 엔진 |
| **Excalibur** | 🟢 `BSD-2-Clause` | https://github.com/excaliburjs/Excalibur | TypeScript 2D 게임 엔진 |
| **KAPLAY** | 🟢 `MIT` | https://github.com/kaplayjs/kaplay | 가볍고 친근한 JS/TS 2D 게임 라이브러리 |

---

## 6. 참고 전용 / 상업 게임에 넣지 말 것 (6종)

| 이름 | 상태 | 링크 | 제외 까닭 |
|---|---|---|---|
| **Conceptual Smooth Rigging** | 🔴 사용권 없음 | https://github.com/gokayfem/conceptual-smooth-rigging | 개념 참고만 (코드 복사 금지) |
| **Scenario for Blender** | 🔴 `GPL-3.0` + 유료 | https://github.com/scenario-labs/blender-plugin | GPL-3.0 조건 + 계정/유료 크레딧 필요 |
| **Kage** | 🔴 사용권 없음 | https://github.com/MengTo/kage | 구경·영감 참고용 |
| **Towers** | 🔴 재사용 금지 | https://github.com/MengTo/towers | 재사용 불가 명시 |
| **Sublevel Studio** | 🔴 재사용 금지 | https://github.com/MengTo/sublevel-studio | 재사용 불가 명시 |
| **Motion Lab** | 🔴 사용권 미확인 | https://patch.gg/blendi/motion-lab | 라이선스 원문 미확인 |

---

## 7. 별 수 스냅샷 (2026-12-28 조회)

| 저장소 | 별 | 사용권 |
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
| `phongdaot/MocapAnything` | 560 | `MIT` *(데이터 주의)* |
| `kevintngo/handcraft` | 534 | `MIT` |
| `directed-games/charbaby` | 432 | `MIT` *(기본 몸 `CC0`)* |
| `na-bey/gait-motion` | 229 | `MIT` |
