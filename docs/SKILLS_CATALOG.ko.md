# 외부 오픈소스 스킬 & 게임 개발 도구 큐레이션 목록

[English](SKILLS_CATALOG.en.md) | [한국어](SKILLS_CATALOG.ko.md) | [← README로 돌아가기](../README.ko.md)

게임 개발자 누구나 안심하고 고를 수 있도록 **라이선스·용도·설치법·복사용 프롬프트**를 함께 정리한 공개 저장소 목록입니다.  
GitHub 기준 확인일: **2026-12-28**.

> **라이선스 신호등 읽는 법**  
> - 🟢 **사용 가능**: `MIT`, `Apache-2.0`, `CC0` — 파는 게임에도 쓸 수 있습니다. 저작권 표시와 라이선스 원문을 함께 남기세요.  
> - 🟡 **조건 확인**: `MIT + Commons Clause` 또는 학습 데이터 별도 조건이 있는 AI 모델 — 배포 전 제한 조건을 꼭 확인하세요.  
> - 🔴 **넣지 말 것**: `GPL-3.0`, 사용권 없음, 재사용 금지, 미확인 — 구경·아이디어 참고 용도로만 봅니다.

---

## 1. 공용 AI 에이전트 스킬 (6종)

게임뿐 아니라 웹앱·문서·디자인 등 **어느 프로젝트에나 두루 쓸 수 있는** 범용 스킬입니다.

### 1.1 Emil Kowalski Skills
- **상태 / 사용권**: 🟢 `MIT`
- **링크**: https://github.com/emilkowalski/skills
- **추천 대상**: 버튼·메뉴·팝오버 움직임을 자연스럽게 설계하고 검수하고 싶은 분 (React/Expo 포함)
- **설치**:
  ```bash
  npx skills@latest add emilkowalski/skills
  # 개별 스킬만 설치:
  # npx skills add https://github.com/emilkowalski/skills --skill emil-design-eng
  ```
- **그대로 복사해 쓰는 말**: `review-animations 기준으로 이 메뉴 컴포넌트의 애니메이션을 검수해서 Before / After / Why 표로 알려줘.`

### 1.2 Impeccable
- **상태 / 사용권**: 🟢 `Apache-2.0`
- **링크**: https://github.com/pbakaus/impeccable · [웹사이트](https://impeccable.style)
- **추천 대상**: AI가 만든 티가 나는 뻔한 프론트엔드 디자인(폰트·배색·여백·계층)을 고치고 싶은 분
- **설치**:
  ```bash
  npx skills add pbakaus/impeccable
  # 또는: npx impeccable install
  ```
- **그대로 복사해 쓰는 말**: `/impeccable init` → `/impeccable critique 랜딩 페이지` → `/impeccable polish 설정 화면`

### 1.3 no-ai-slop
- **상태 / 사용권**: 🟢 `MIT`
- **링크**: https://github.com/petergyang/no-ai-slop
- **추천 대상**: 스토어 소개문·개발일지·안내문에서 AI 특유의 과장·대비 구문(20여 패턴)을 깔끔히 빼고 싶은 분
- **설치**:
  ```bash
  npx skills add petergyang/no-ai-slop --skill no-ai-slop --global --yes
  ```
- **그대로 복사해 쓰는 말**: `/no-ai-slop [초안 붙여넣기]` · 수정 없이 AI 티 여부만 점검: `/no-ai-slop is this slop? [초안 붙여넣기]`

### 1.4 dream-loop
- **상태 / 사용권**: 🟢 `MIT` *(참고: 목표 시안 생성 기능을 쓸 때는 외부 API 키가 필요할 수 있음)*
- **링크**: https://github.com/achimala/dream-loop
- **추천 대상**: 목표 그림 생성 → 씬 구현 → 비평 에이전트 스크린샷 비교를 반복해 3D/웹 그래픽 완성도를 끌어올리고 싶은 분
- **설치**:
  ```bash
  npx -y skills add achimala/dream-loop
  ```
- **그대로 복사해 쓰는 말**: `Three.js로 아이소메트릭 판타지 신전 씬을 만들고 dream-loop로 비평 통과할 때까지 반복 개선해줘.`

### 1.5 agent-desktop
- **상태 / 사용권**: 🟢 `Apache-2.0`
- **링크**: https://github.com/vercel-labs/agent-desktop
- **추천 대상**: AI가 접근성 트리 기반으로 macOS·Windows·Linux 네이티브 앱 화면을 보고 클릭·입력·검증하게 하고 싶은 분
- **설치**: 저장소 안내에 따라 CLI + 스킬 연동 (`npx skills add vercel-labs/agent-desktop`)
- **그대로 복사해 쓰는 말**: `agent-desktop으로 앱 창을 스냅샷 찍고 Export 버튼을 눌러 다이얼로그가 열렸는지 확인해줘.`

### 1.6 REA (`reverse-engineer-anything`)
- **상태 / 사용권**: 🟢 `MIT`
- **링크**: https://github.com/morluto/rea
- **추천 대상**: 배포된 실행 파일·앱·Electron/JS 패키지의 실제 동작과 크래시 원인을 분석하고 싶은 분
- **설치**: 스킬 설치 + MCP 연결 점검 (`npx -y rea-agents doctor --client <클라이언트>`)
- **그대로 복사해 쓰는 말**: `REA로 이 패키징된 빌드를 분석해서 시작 직후 종료되는 원인을 찾아줘.`

---

## 2. 게임 · 창작 특화 에이전트 스킬 (3종)

| 이름 | 사용권 | 링크 | 설명 및 설치 |
|---|---|---|---|
| **MengTo/Skills** | 🟢 `MIT` | https://github.com/MengTo/Skills | 실사 실내, 전투 동작, 사계절, 농사, 소리, 랜딩 페이지, Three.js 등 작업 설명서 대규모 모음. 설치: `npx skills add mengto/skills` (개별: `--skill <이름>`). |
| **Unreal Engine Skills** | 🟢 `MIT` | https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin | 에픽게임즈 공식 Claude Code 플러그인. 언리얼 편집기에서 배치·재질·효과 작업을 지시. |
| **pixelcore** | 🟢 `MIT` | https://github.com/xikhar/pixelcore | 내장 WebGL2 엔진으로 조명·레이어가 살아있는 도트 게임·애니메이션·루프를 제작하는 스킬. 설치: `npx skills add xikhar/pixelcore -g`. |

---

## 3. 상업 게임용 오픈소스 3D 에셋 · 동작 · 인물 도구 (6종)

| 이름 | 사용권 | 링크 | 게임 활용처 및 주의점 |
|---|---|---|---|
| **Handcraft** | 🟢 `MIT` | https://github.com/kevintngo/handcraft · [미리보기](https://kevintngo.github.io/handcraft/) | 양손 동작 64개(언리얼·블렌더·glTF). 도끼 쥐기, 문손잡이, 서랍, 밧줄, 상자 들기에 바로 활용. |
| **Gait Motion** | 🟢 `MIT` | https://github.com/na-bey/gait-motion | 걷기·가볍게 뛰기·전환 곡선을 숫자로 만드는 파이썬 견본. 적/NPC 발 구름과 골반 높이 튜닝에 적합. |
| **MoCapAnything V2** | 🟡 `MIT` *(데이터 주의)* | https://github.com/phongdaot/MocapAnything · [브라우저 체험](https://huggingface.co/spaces/kehong/MoCapAnythingV2) | 영상 1개에서 움직임을 뽑아 우리 뼈대에 맞춘 BVH로 내보냄. **아래 상업 사용 주의사항 필독.** |
| **Mesh2Hair** | 🟢 `MIT` | https://github.com/vibegameengine/mesh-2-hair | 덩어리 머리 모양을 머리카락 가닥으로 변환. 가까이서 보는 주인공/NPC에 적합. |
| **Humanoit** | 🟢 `MIT` | https://github.com/azakhary/humanoit · [열어보기](https://humanoit.dev/) | 얼굴·몸 빚기, 가닥 머리, 옷 제작 인물 편집기. NPC/감염자 가짓수 확장에 유용. |
| **charbaby** | 🟢 `MIT` *(기본 몸 `CC0`)* | https://github.com/directed-games/charbaby | 사진 여러 장으로 뼈대 있는 실사 인물 생성(언리얼 내보내기 지원). 개발 중이라 사람 눈 검사 전 시험 용도로 권장. |

> **MoCapAnything V2 상업 사용 주의사항**  
> - 배경 지우기에 쓰는 `RMBG-1.4`는 BRIA의 별도 조건을 따르므로 **사용하지 않습니다**.  
> - 동물 움직임 자료는 Truebones 조건을 따르므로 **사용하지 않습니다**.  
> - 코드와 배포 모델은 MIT지만, 저자 설명상 동물 움직임에 Truebones 자료가 쓰였으므로 유료 게임에 넣기 전 상업 사용 조건을 한 번 더 확인하세요.

---

## 4. 웹게임 UI · 셰이더 · 그래픽 부품 (7종)

| 이름 | 사용권 | 링크 | 내용 |
|---|---|---|---|
| **ThreeUI** | 🟢 `MIT` | https://github.com/MengTo/threeui · [보기](https://threeui.com) | Three.js 3D 웹 부품과 데모 모음. |
| **Canvas UI** | 🟡 `MIT + Commons Clause` | https://github.com/DavidHDev/canvas-ui · [보기](https://canvasui.dev) | 실제 버튼·글자 위에 유리 깨짐·종이 벗겨짐 효과 적용. **완성된 게임 안에는 사용 가능, 부품 자체 판매는 불가.** |
| **Shaders** | 🟢 `MIT` | https://github.com/shader-effects-inc/shaders | 무늬·유리·금속·빛 효과 부품 200여 개. |
| **Paper Shaders** | 🟢 `Apache-2.0` | https://github.com/paper-design/shaders · [보기](https://shaders.paper.design) | 의존성 없이 가볍게 쓰는 배경 셰이더 효과. |
| **vgpu** | 🟢 `MIT` | https://github.com/vercel-labs/vgpu | 같은 그래픽 코드를 브라우저와 서버에서 함께 실행. |
| **Hairline** | 🟢 `MIT` | https://github.com/lucasmarkes/hairline · [보기](https://hairline.lucasmarkes.com) | 마우스 움직임에 반응하는 선 그림 효과. |
| **pixelcore** | 🟢 `MIT` | https://github.com/xikhar/pixelcore | 내장 WebGL2 도트 엔진 + AI 스킬 (2절 중복 안내). |

---

## 5. 참고 전용 / 상업 게임에 넣지 말 것 (6종)

| 이름 | 상태 | 링크 | 제외 까닭 |
|---|---|---|---|
| **Conceptual Smooth Rigging** | 🔴 사용권 없음 | https://github.com/gokayfem/conceptual-smooth-rigging | 사용권 표시가 없어 개념만 참고합니다. |
| **Scenario for Blender** | 🔴 `GPL-3.0` + 유료 | https://github.com/scenario-labs/blender-plugin | GPL-3.0 조건에 계정·유료 크레딧이 필요합니다. |
| **Kage** | 🔴 사용권 없음 | https://github.com/MengTo/kage · [보기](https://mengto.github.io/kage/) | 사용권 표시가 없어 구경만 합니다. |
| **Towers** | 🔴 재사용 금지 | https://github.com/MengTo/towers · [보기](https://mengto.github.io/towers) | 다시 쓸 권리를 주지 않는다고 명시되어 있습니다. |
| **Sublevel Studio** | 🔴 재사용 금지 | https://github.com/MengTo/sublevel-studio · [보기](https://mengto.github.io/sublevel-studio) | 다시 쓸 권리를 주지 않는다고 명시되어 있습니다. |
| **Motion Lab** | 🔴 사용권 미확인 | https://patch.gg/blendi/motion-lab | 사용권 원문을 확인하지 못했습니다. (MoCapAnything V2 주의사항 확인 후 대체 권장) |

*공개 저장소를 찾지 못한 항목:* [Stageshow](https://benji.org/stageshow), [Sumiro](https://xikhar.github.io/sumiro).

---

## 6. 별 수 & 마지막 수정일 (2026-12-28 조회)

| 저장소 | 별 | 마지막 수정 |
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
