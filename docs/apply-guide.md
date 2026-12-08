# Lex6 디자인 스킬 적용 가이드

AI에게 화면을 만들게 할 때 Lex6 디자인 스킬을 따르게 하는 방법을 도구별로 정리했습니다.
어느 도구든 원리는 같습니다.

1. **규칙**을 도구가 늘 읽는 곳(스킬·지침·규칙 파일)에 넣고
2. **표준 파일**(`tokens.css`, `components.css`, `components.js`)을 프로젝트나 대화에 함께 둡니다.

**가장 쉬운 방법**: `lex6-design-guide.html` 한 파일을 AI에 올리고, 그 안의 'AI 요청문'을 붙여 넣습니다. 도구마다 늘 적용되게 하려면 아래 방법을 씁니다.

도구별 규칙 파일은 `integrations/` 폴더에 준비되어 있습니다. 모두 `integrations/core-rules.md` 한 곳에서 만들어지므로, 규칙을 고칠 때는 그 파일만 고치고 `python -I tools/package.py <폴더>`를 다시 돌립니다.

| 도구 | 넣는 곳 | 쓰는 파일 |
|---|---|---|
| Claude (claude.ai) | 스킬 올리기 | `lex6-design-skill-v*.zip` |
| Claude 프로젝트 | 프로젝트 지침 + 파일 | `integrations/claude-project-instructions.md` |
| Claude Code | `~/.claude/skills/` | 이 폴더 전체 |
| ChatGPT | 프로젝트 또는 GPT 지침 + 파일 | `integrations/chatgpt-instructions.md` |
| Gemini | Gem 지침 + 파일 | `integrations/chatgpt-instructions.md` |
| Codex 등 AGENTS.md 도구 | 저장소 루트 `AGENTS.md` | `integrations/AGENTS.md` |
| Cursor | `.cursor/rules/` | `integrations/cursor/lex6-design.mdc` |
| GitHub Copilot | `.github/copilot-instructions.md` | `integrations/copilot-instructions.md` |

---

## 1. Claude (claude.ai) — 스킬로 올리기 (가장 확실)

스킬은 화면 작업을 할 때 Claude가 스스로 꺼내 읽는 규칙 묶음입니다.

1. claude.ai에서 **설정 → 기능(Capabilities)** 으로 가서 **스킬(Skills)** 이 켜져 있는지 확인합니다.
2. **스킬 올리기(Upload skill)** 를 누르고 `lex6-design-skill-v2.3.zip`을 고릅니다.
3. 예전 이름(`gyeol-design-standard`)이나 예전 버전으로 올린 스킬이 있으면 먼저 지운 뒤 올립니다.
4. 대화에서 "업무 신청 화면 만들어줘"처럼 요청하면 표준을 따릅니다. 확실히 하려면 "결 디자인으로", "공 디자인으로", "동 디자인으로", "브루 디자인으로", "심 디자인으로", "단 디자인으로"를 붙입니다.

> 메뉴 이름은 claude.ai 화면 개편에 따라 조금 다를 수 있습니다. "스킬"을 찾으면 됩니다.

### Claude 프로젝트만 쓸 때

스킬을 쓸 수 없는 환경이면 프로젝트에 넣습니다.

1. 새 프로젝트를 만듭니다.
2. **지침(Instructions)** 에 `integrations/claude-project-instructions.md` 내용을 붙여 넣습니다.
3. **프로젝트 지식(파일)** 에 `tokens.css`, `components.css`, `components.js`, `SKILL.md`, `references/controls.md`를 올립니다.

## 2. Claude Code

### 플러그인으로 설치 (권장, 여섯 디자인 한 번에)

```text
/plugin marketplace add Lex6won/lex6-design-skill
/plugin install lex6-design-skill@lex6
```

셸에서는 `claude plugin marketplace add Lex6won/lex6-design-skill`, `claude plugin install lex6-design-skill@lex6`. 새 버전은 `/plugin marketplace update lex6` 다음 다시 설치합니다. 저장소가 비공개이면 GitHub에 로그인된 git이 있어야 합니다.

### 스킬 폴더에 직접 두기

```bash
git clone https://github.com/Lex6won/lex6-design-skill.git ~/.claude/skills/lex6-design-skill
# 압축 파일로 받을 때: lex6-design-skill-v2.3.zip을 풀면 나오는 lex6-design-skill 폴더를
# ~/.claude/skills/ 아래에 둡니다 (Windows: C:\Users\<사용자>\.claude\skills\lex6-design-skill)
```

플러그인과 직접 두기를 함께 하면 같은 스킬이 두 번 보이니 한 가지만 씁니다.
`~/.claude/CLAUDE.md`에 한 줄 넣어 두면 화면 작업마다 스킬을 먼저 읽습니다.

```markdown
화면이 있는 개발은 lex6-design-skill 스킬(Lex6 디자인 스킬)을 먼저 읽고 적용한다.
```

### 한 프로젝트에만 적용

프로젝트의 `.claude/skills/lex6-design-skill/`에 같은 폴더를 둡니다. 팀원 모두 같은 표준을 쓰게 됩니다.

### 만든 화면 점검

```text
"이 화면 Lex6 디자인 스킬대로 만들고, layout-audit로 넘침 점검까지 해줘"
```

## 3. ChatGPT

### 프로젝트로 (여러 대화에서 계속 쓸 때)

1. 왼쪽 목록에서 **새 프로젝트**를 만듭니다.
2. 프로젝트 **지침(Instructions)** 에 `integrations/chatgpt-instructions.md` 내용을 붙여 넣습니다.
3. **파일 추가**로 `tokens.css`, `components.css`, `components.js`, `SKILL.md`, `references/controls.md`를 올립니다.
4. 그 프로젝트 안에서 "결 디자인으로 민원 접수 화면 HTML 만들어줘"처럼 요청합니다.

### GPT로 (다른 사람에게도 나눠 줄 때)

1. **GPT 만들기 → 구성(Configure)** 으로 갑니다.
2. **지침**에 `integrations/chatgpt-instructions.md` 내용을 붙여 넣습니다.
3. **지식(Knowledge)** 에 위 다섯 파일을 올립니다.
4. **코드 인터프리터**를 켜면, 만든 HTML을 표준 CSS와 함께 파일로 받을 수 있습니다.

> ChatGPT는 올린 CSS를 가끔 요약하거나 값을 지어냅니다. "tokens.css 값을 그대로 써"라고 한 번 더 말하면 정확해집니다.

## 4. Gemini

**Gem 만들기**에서 **지침**에 `integrations/chatgpt-instructions.md` 내용을 붙여 넣고, **지식**에 같은 다섯 파일을 올립니다.

## 5. Codex 등 AGENTS.md를 읽는 코딩 도구

1. 프로젝트에 `design/` 폴더를 만들고 `tokens.css`, `components.css`, `components.js`, `variants.css`, `references/`를 복사합니다.
2. 저장소 루트의 `AGENTS.md`에 `integrations/AGENTS.md` 내용을 넣습니다. 이미 있으면 "## 화면 디자인" 절로 붙입니다.

## 6. Cursor

1. 프로젝트에 `design/` 폴더를 만들고 표준 파일을 복사합니다.
2. `integrations/cursor/lex6-design.mdc`를 프로젝트의 `.cursor/rules/lex6-design.mdc`로 복사합니다.
   - HTML·CSS·JSX·TSX·Vue·Svelte 파일을 다룰 때 자동으로 붙습니다.

## 7. GitHub Copilot

1. 프로젝트에 `design/` 폴더를 만들고 표준 파일을 복사합니다.
2. `integrations/copilot-instructions.md`를 저장소의 `.github/copilot-instructions.md`로 복사합니다.
   - 이미 있으면 내용을 뒤에 붙입니다.

## 8. 그 밖의 도구

규칙 파일을 지원하는 도구(Windsurf, Cline, v0, Lovable 등)는 `integrations/core-rules.md` 내용을 그 도구의 규칙·지침 칸에 붙여 넣고, 표준 파일을 함께 올리면 됩니다.

---

## 표준 파일을 프로젝트에 넣는 방법

| 프로젝트 | 방법 |
|---|---|
| HTML·FastAPI·Jinja | `static/` 등에 `tokens.css`, `components.css`, `components.js`를 복사해 `<link>`·`<script>`로 불러오기 |
| Tailwind | `tailwind-preset.js`를 프리셋으로 등록하고 `tokens.css`도 불러오기 |
| React·Next.js | 전역 CSS에서 `tokens.css`, `components.css`를 불러오기 |
| Streamlit | `.streamlit/config.toml` 색 설정 + 서명 CSS(`references/adapters.md` 5절) |
| React Native·Expo | `tokens.ts`를 `src/theme/`에 복사 |

자세한 코드는 `references/adapters.md`에 있습니다.

### 저장소를 공개하면 CDN으로도 쓸 수 있습니다

GitHub 저장소를 공개로 두고 버전 태그(예: `v2.3`)를 달면, 파일을 복사하지 않고 바로 불러올 수 있습니다.

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/Lex6won/lex6-design-skill@v2.3/tokens.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/Lex6won/lex6-design-skill@v2.3/components.css">
<script src="https://cdn.jsdelivr.net/gh/Lex6won/lex6-design-skill@v2.3/components.js"></script>
```

폐쇄망(내부망) 서비스는 CDN 대신 파일을 복사해 쓰고, Pretendard 글꼴 파일도 함께 둡니다.

## 디자인·크기 고르기 (모든 도구 공통)

```html
<html lang="ko" data-style="gong" data-size="lg" data-theme="dark">
```

| 속성 | 값 | 뜻 |
|---|---|---|
| `data-style` | 없음 · `gong` · `dong` · `bru` · `sim` · `dan` | 결 · 공 · 동 · 브루 · 심 · 단 (공·동·브루·심·단은 `variants.css` 필요) |
| `data-size` | 없음 · `lg` · `xl` | 보통 · 크게 · 아주 크게 |
| `data-theme` | 없음 · `light` · `dark` | OS 설정 따름 · 라이트 · 다크 |

사용자가 직접 고르게 하려면 버튼에 `data-ds-size="md|lg|xl"`을 답니다. components.js가 바꾸고 기억합니다.

## 서명과 낙관

- **서명(의무)**: `tokens.css`·`components.css`를 불러오면 모든 화면 오른쪽 아래에 워드마크 "© 2026 LEX6"이 자동으로 붙습니다. AI 도구에도 "지우지 말라"는 규칙이 들어 있습니다. 표준 CSS를 쓰지 않는 곳(Streamlit 등)은 `references/adapters.md` 5절 코드를 넣습니다.
- **낙관(자유 활용)**: `assets/brand/`의 파일을 프로필 아이콘·문서 끝·발표 표지·파비콘 등에 씁니다.

| 파일 | 쓰는 곳 |
|---|---|
| `lex6-seal.svg` | 웹·피그마·일러스트레이터(글자 부분이 투명) |
| `lex6-seal-solid.svg` | 한글·파워포인트·워드(투명 처리를 못 읽는 프로그램) |
| `lex6-seal-mono.svg` | 흑백 인쇄·팩스 |
| `lex6-seal.pdf` | 인쇄소·한글 문서에 벡터로 넣을 때 |
| `lex6-seal-1024.png` · `-256.png` · `-64.png` | 프로필 사진·앱 아이콘·파비콘(배경 투명) |
| `lex6-wordmark.svg` | 서명 워드마크 원본(문서 끝 서명 등) |
