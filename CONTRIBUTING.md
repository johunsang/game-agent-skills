# Contributing / 기여 가이드

[English](#english) | [한국어](#한국어)

---

## English

Thank you for contributing to **Game Agent Skills**! Keep contributions clean, practical, bilingual, and safe for commercial game developers.

### 1. Adding a Built-in Skill (`skills/<skill-name>/SKILL.md`)

- Folder name must be lowercase `kebab-case` (e.g., `game-audio-mix-qa`).
- Required YAML frontmatter:
  ```yaml
  ---
  name: game-audio-mix-qa
  description: Short English purpose + use cases. 한국어 키워드 및 사용 시점도 함께 적습니다.
  ---
  ```
  - `name` must match the parent folder name exactly.
  - Include both English and Korean triggers in `description` so agents pick it up in either language.
- Write original, MIT-compatible instructions with:
  1. Clear **When to Use** bullets (EN & KO).
  2. Concise, repeatable **Workflow** steps.
  3. Concrete **Checklist / QA Gate**.
  4. **Copy-Paste Prompts** (English & Korean).
- Do **not** include personal local paths (e.g., absolute home directory paths), API keys, private repo names, or unverified licensing claims.

### 2. Adding an External Repository to `docs/`

- Update **both** `docs/SKILLS_CATALOG.en.md` and `docs/SKILLS_CATALOG.ko.md`.
- Always verify the license directly from the repository before adding.
- Classify clearly using the traffic-light guide: 🟢 Safe (`MIT`/`Apache-2.0`/`CC0`), 🟡 Conditional (`Commons Clause` or dataset caveats), 🔴 Reference Only (`GPL-3.0`, No License, All Rights Reserved, Unverified).

### 3. Validate Before Submitting

```bash
python3 scripts/validate_skills.py
```

Ensure it exits with code `0` and zero errors.

---

## 한국어

**Game Agent Skills**에 기여해 주셔서 감사합니다! 모든 기여는 **간결하고 실전적이며, 한·영 병기와 상업 게임 라이선스 안전성**을 지키는 것을 원칙으로 합니다.

### 1. 새 내장 스킬 추가 (`skills/<skill-name>/SKILL.md`)

- 폴더 이름은 영문 소문자 `kebab-case`로 작성합니다 (예: `game-audio-mix-qa`).
- 필수 YAML frontmatter:
  ```yaml
  ---
  name: game-audio-mix-qa
  description: Short English purpose + use cases. 한국어 키워드 및 사용 시점도 함께 적습니다.
  ---
  ```
  - `name`은 반드시 폴더 이름과 정확히 일치해야 합니다.
  - 에이전트가 한글·영어 어느 쪽으로 질문해도 잘 찾도록 두 언어 키워드를 모두 넣으세요.
- 100% 자체 작성 MIT 호환 내용으로 아래 4가지를 포함하세요:
  1. 언제 쓰는지 (**When to Use / 언제 쓰나요**)
  2. 따라 하기 쉬운 **작업 절차 (Workflow)**
  3. 구체적인 **검수 체크리스트 / QA 기준**
  4. 그대로 복사해 쓰는 **프롬프트 예시 (한글·영어)**
- 개인 로컬 경로(예: 절대 홈 디렉터리 경로), API 키, 비공개 프로젝트명, 확인되지 않은 라이선스 정보는 절대 넣지 마세요.

### 2. 외부 오픈소스 항목 추가 (`docs/`)

- `docs/SKILLS_CATALOG.en.md`와 `docs/SKILLS_CATALOG.ko.md` **양쪽 모두** 업데이트하세요.
- 저장소 원문에서 라이선스를 직접 확인한 뒤 신호등 기준(🟢 안전 / 🟡 조건 확인 / 🔴 참고 전용)으로 정확히 분류하세요.

### 3. 제출 전 자동 검증

```bash
python3 scripts/validate_skills.py
```

오류 없이 종료 코드 `0`이 나오는지 확인해 주세요.
