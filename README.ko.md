<div align="center">

# 🎮 Game Agent Skills

**게임 개발을 위한 오픈소스 한·영(한국어 & English) AI 에이전트 전용 스킬 모음집**

[![License: MIT](https://img.shields.io/badge/License-MIT-22c55e.svg?style=flat-square)](LICENSE)
[![내장 스킬](https://img.shields.io/badge/내장%20스킬-9종-3b82f6.svg?style=flat-square)](#-내장-게임-ai-스킬-9종-100-자체-제작--mit)
[![외부 큐레이션](https://img.shields.io/badge/외부%20오픈소스-27개-f59e0b.svg?style=flat-square)](docs/SKILLS_CATALOG.ko.md)
[![지원 언어](https://img.shields.io/badge/언어-한국어%20%7C%20EN-8b5cf6.svg?style=flat-square)](README.md)
[![호환 에이전트](https://img.shields.io/badge/Agents-Claude%20Code%20%C2%B7%20Antigravity%20%C2%B7%20Cursor%20%C2%B7%20Codex-111827.svg?style=flat-square)](#-1분-빠른-시작-초보자도-그대로-따라-하기)

[**English**](README.md) · [**한국어 가이드**](README.ko.md) · [**외부 목록 (KO)**](docs/SKILLS_CATALOG.ko.md) · [**External Catalog (EN)**](docs/SKILLS_CATALOG.en.md) · [**기여 가이드**](CONTRIBUTING.md)

</div>

---

> [!TIP]
> **AI 에이전트 스킬(Skill)이란?**  
> `SKILL.md` 작업 설명서(YAML 머리말 + 단계별 절차 + 체크리스트 + QA 기준)가 들어 있는 가벼운 폴더입니다. 한 번 설치해 두면 복잡한 프롬프트를 매번 길게 쓰지 않아도, **Claude Code, Antigravity, Cursor, Codex, Gemini CLI**에 평소 말투로 요청할 때 AI가 전문가 순서대로 작업합니다.

```mermaid
flowchart LR
    A["💬 자연어 요청<br/>(한국어 / English)"] --> B["🧠 맞는 SKILL.md<br/>자동 선택"]
    B --> C["🛠️ 설계 · 제작<br/>(루프 · 모션 · 셰이더 · UI)"]
    C --> D["🔍 비평 & QA 검문<br/>(스크린샷 · 전투 · 라이선스)"]
    D --> E["🚀 출시 준비 완료<br/>(빌드 · 스토어 문구 · NOTICE)"]
```

---

## ⚡ 1분 빠른 시작 (초보자도 그대로 따라 하기)

### 1. 내장 게임 스킬 9종 한 번에 설치하기

```bash
npx skills add johunsang/game-agent-skills
```

원하는 **스킬 1개만** 골라 설치하기:

```bash
npx skills add johunsang/game-agent-skills --skill game-combat-feel-qa
```

**전역(모든 프로젝트 공용)** 설치 또는 수동 복사:

```bash
# 방법 A: CLI 전역 설치
npx skills add johunsang/game-agent-skills --global

# 방법 B: 저장소 클론 후 직접 복사
git clone https://github.com/johunsang/game-agent-skills.git
cp -r game-agent-skills/skills/* ~/.agents/skills/    # 공용 (Antigravity / Codex / 멀티 에이전트)
# 또는: cp -r game-agent-skills/skills/* ~/.claude/skills/   # Claude Code
# 또는: cp -r game-agent-skills/skills/* ~/.cursor/skills/   # Cursor
```

### 2. 채팅창에서 편하게 쓰기 (코딩 명령 불필요)

```text
game-design-loop로 점프 조작감(코요테 타임·입력 버퍼)을 다듬고 10분 플레이테스트 계획을 짜줘.
```

```text
game-license-auditor로 이 게임에 들어갈 오픈소스 코드, 3D 에셋, AI 모델의 상업 사용 가능 여부를 검사해줘.
```

---

## 🎯 상황별 빠른 추천 치트시트 (5초 만에 고르기)

| 지금 막힌 상황 | 추천 스킬 | 그대로 복사해 쓰는 말 |
|---|---|---|
| 조작이 답답하거나 플레이테스트 계획을 짜고 싶을 때 | [`game-design-loop`](skills/game-design-loop/SKILL.md) | `game-design-loop로 점프 허용 시간을 2가지로 비교하는 플레이테스트 시트를 만들어줘.` |
| 3D·웹 게임 화면이 밋밋해 반복해서 고치고 싶을 때 | [`game-visual-critic-loop`](skills/game-visual-critic-loop/SKILL.md) | `game-visual-critic-loop로 목표 분위기를 정하고 스크린샷 비평 루프 3회를 돌려줘.` |
| 캐릭터 손 동작·보행·영상→모캡·머리카락 파이프라인이 필요할 때 | [`game-animation-rigging-pipeline`](skills/game-animation-rigging-pipeline/SKILL.md) | `game-animation-rigging-pipeline으로 우리 뼈대 기준 동작 소스와 라이선스 체크리스트를 정리해줘.` |
| 전투 타격감·적 공격 예고·히트박스를 점검하고 싶을 때 | [`game-combat-feel-qa`](skills/game-combat-feel-qa/SKILL.md) | `game-combat-feel-qa로 적 예고 동작, 히트스톱, 히트박스를 점검하고 전투 점수표를 만들어줘.` |
| HUD·메뉴·버튼 움직임이 뻔하고 AI 티가 날 때 | [`game-ui-motion-polish`](skills/game-ui-motion-polish/SKILL.md) | `game-ui-motion-polish로 패드/키보드 포커스 이동과 이징 곡선을 다듬고 AI 티 나는 UI를 고쳐줘.` |
| Three.js/WebGL 조명·셰이더·파티클을 60fps로 넣고 싶을 때 | [`game-shader-webgl-effects`](skills/game-shader-webgl-effects/SKILL.md) | `game-shader-webgl-effects로 안개와 타격 불꽃 효과를 추가하고 60fps 성능 예산에 맞춰줘.` |
| 2D·도트 게임의 해상도·팔레트·패럴랙스·물리를 잡을 때 | [`game-2d-pixel-craft`](skills/game-2d-pixel-craft/SKILL.md) | `game-2d-pixel-craft로 정수 배율 스케일링, 16색 팔레트, 깔끔한 루프 타이밍을 점검해줘.` |
| 파는 게임에 오픈소스·에셋·AI 모델을 써도 될지 확인할 때 | [`game-license-auditor`](skills/game-license-auditor/SKILL.md) | `game-license-auditor로 의존성·에셋·모델을 신호등 표로 분류하고 NOTICE 초안을 써줘.` |
| 스팀·앱스토어·웹게임 출시 QA·소개문·트레일러를 준비할 때 | [`game-release-store-kit`](skills/game-release-store-kit/SKILL.md) | `game-release-store-kit으로 빌드 성능 QA, 캡처 목록, AI 티 없는 스토어 소개문을 작성해줘.` |
| 외부 오픈소스 셰이더·모캡·공용 스킬을 찾고 싶을 때 | [외부 카탈로그](docs/SKILLS_CATALOG.ko.md) | `docs/SKILLS_CATALOG.ko.md에서 MIT·Apache-2.0 도구와 공용 AI 스킬을 골라줘.` |

---

## 📦 내장 게임 AI 스킬 9종 (100% 자체 제작 · MIT)

모든 내장 스킬은 외부 유료 서비스에 종속되지 않으며, **한국어와 영어 트리거 설명**이 모두 들어 있어 어느 언어로 요청해도 잘 작동합니다.

| 스킬 | 다루는 분야 | 주요 산출물 |
|---|---|---|
| [`game-design-loop`](skills/game-design-loop/SKILL.md) | 핵심 루프·조작감·난이도·플레이테스트 | 루프 요약, 튜닝 변수, 가설 기반 플레이테스트 시트 |
| [`game-visual-critic-loop`](skills/game-visual-critic-loop/SKILL.md) | 목표 시안 기반 그래픽 반복 개선 | 기준 점수표, 스크린샷 차이 비평, 회차별 개선 로그 |
| [`game-animation-rigging-pipeline`](skills/game-animation-rigging-pipeline/SKILL.md) | 손 포즈·보행·모캡·헤어 연결 | 리타겟팅 체크리스트, 소스 분기표, 데이터 라이선스 검문 |
| [`game-combat-feel-qa`](skills/game-combat-feel-qa/SKILL.md) | 전투 가독성·히트박스·타격감·QA | 예고 타이밍표, 히트스톱/사운드 점검, 전투 점수표 |
| [`game-ui-motion-polish`](skills/game-ui-motion-polish/SKILL.md) | 게임 HUD·메뉴·입력 포커스·모션 | 포커스 이동 지도, 이징 토큰, AI 티 제거 체크리스트 |
| [`game-shader-webgl-effects`](skills/game-shader-webgl-effects/SKILL.md) | WebGL/WebGPU/Three.js 시각 효과 | 이펙트 레이어 계획, 폴백 규칙, 60fps 예산 점검표 |
| [`game-2d-pixel-craft`](skills/game-2d-pixel-craft/SKILL.md) | 2D·도트 게임 및 2D 물리 | 정수 배율 규칙, 팔레트 잠금, 패럴랙스·루프 QA |
| [`game-license-auditor`](skills/game-license-auditor/SKILL.md) | 상업 게임 라이선스 안전 검사 | 신호등 분류표, 차단 목록, `NOTICE` 고지문 초안 |
| [`game-release-store-kit`](skills/game-release-store-kit/SKILL.md) | 출시 빌드 QA·스토어 패키지 | 성능/바이너리 체크리스트, 트레일러 구성표, 스토어 문구 |

---

## 🌐 외부 오픈소스 스킬 & 게임 도구 큐레이션 목록

공용 AI 스킬, 엔진 특화 스킬, 3D 애니메이션·인물 도구, 웹 셰이더, 참고 전용 저장소 **27개**를 라이선스 기준으로 깔끔하게 분류한 문서입니다.

- **한국어**: [`docs/SKILLS_CATALOG.ko.md`](docs/SKILLS_CATALOG.ko.md)
- **English**: [`docs/SKILLS_CATALOG.en.md`](docs/SKILLS_CATALOG.en.md)

주요 수록 항목: **Emil Kowalski Skills**, **Impeccable**, **no-ai-slop**, **dream-loop**, **agent-desktop**, **REA**, **MengTo/Skills**, **Unreal Engine Skills**, **pixelcore**, **Handcraft**, **Gait Motion**, **MoCapAnything V2**, **Mesh2Hair**, **Humanoit**, **charbaby**, **ThreeUI**, **Canvas UI**, **Shaders**, **Paper Shaders**, **vgpu**, **Hairline**.

---

## 🚦 상업 게임 라이선스 신호등 읽기

> [!IMPORTANT]
> 저장소 배지가 `MIT`여도 내부에 쓰인 보조 모델(예: `RMBG-1.4`)이나 학습 데이터(예: Truebones)에 별도 조건이 있을 수 있습니다. 유료 게임 출시 전에는 반드시 코드와 데이터 조건을 따로 확인하세요.

| 표시 | 라이선스 유형 | 파는 게임 사용 기준 |
|---|---|---|
| 🟢 **사용 가능** | `MIT`, `Apache-2.0`, `CC0` | 상업 게임에 넣어도 됩니다. 저작권 표시와 라이선스 원문만 `THIRD_PARTY_NOTICES.md` 등에 함께 남기세요. |
| 🟡 **조건 확인** | `MIT + Commons Clause`, 학습 데이터 조건이 있는 AI 모델 | 배포 전 세부 조건을 꼭 읽으세요. 보통 완성한 게임 안에 포함할 수는 있지만, **부품·도구 자체를 되팔 수는 없습니다**. |
| 🔴 **넣지 말 것** | `GPL-3.0`, 사용권 없음, 재사용 금지, 미확인 | 닫힌 상업 게임에 코드나 파일을 직접 넣지 마세요. 아이디어 참고나 구경 용도로만 씁니다. |

---

## 🗂 저장소 구조

```text
game-agent-skills/
├── README.md                              # English guide
├── README.ko.md                           # 한국어 가이드 (현재 문서)
├── CONTRIBUTING.md                        # 한·영 병기 기여 가이드
├── LICENSE                                # MIT License
├── docs/
│   ├── SKILLS_CATALOG.en.md               # 외부 오픈소스 목록 (EN)
│   └── SKILLS_CATALOG.ko.md               # 외부 오픈소스 목록 (KO)
├── scripts/
│   └── validate_skills.py                 # frontmatter·링크·개인정보·목록 검증 스크립트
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

## 🛠 기여 및 검증

새 스킬이나 외부 오픈소스 항목을 추가하려면 [`CONTRIBUTING.md`](CONTRIBUTING.md)를 참고하고, PR 전에 아래 검증 스크립트를 실행하세요.

```bash
python3 scripts/validate_skills.py
```

## 라이선스

이 저장소의 자체 제작 스킬·문서·스크립트는 모두 [MIT License](LICENSE)로 공개됩니다. `docs/`에 링크된 외부 프로젝트는 각 프로젝트의 라이선스를 따릅니다.
