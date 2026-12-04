# Lex6 디자인 스킬 (v1.9.2)

웹·업무 도구·대시보드·모바일 앱 화면을 한 가지 결로 만들기 위한 개인 디자인 표준입니다.
**결·공·포털·브루 네 디자인**을 같은 부품으로 담았고, 한 번 설치하면 네 디자인을 모두 씁니다.
색·글꼴·간격 토큰, 부품 CSS, 동작 JS, 시안, 자동 점검 도구, AI 도구 연동 파일을 한곳에 담았습니다.

![결·공·포털·브루 네 디자인의 같은 랜딩 화면](docs/images/designs-landing.png)

## 어디에 쓰나요

| 형태 | 예 |
|---|---|
| **웹 사이트** | 서비스 소개·랜딩, 안내 페이지 |
| **업무 도구·대시보드** | 관리자 화면, 목록·상세, 신청서, 점검 현황 |
| **모바일 앱·모바일 웹** | 목록·상세·바텀시트, 탭바 화면 |
| **책자형 문서** | 쪽을 넘겨 읽는 안내 책자·용어집(HTML) |
| **카드뉴스** | 한 장씩 넘기는 SNS·교육용 카드(HTML) |

책자형과 카드뉴스는 실제로 만들어 확인했습니다. 같은 부품(`.card`, `.badge`, `.two-tone` 제목 등)을 쓰고 디자인만 바꾸면 됩니다. 예시는 [`examples/card-news.html`](examples/card-news.html)(주소에 `?style=bru`처럼 디자인을 붙여 엽니다).

![같은 카드뉴스를 네 디자인으로](docs/images/designs-cardnews.png)

## 설치 (한 번에 네 디자인 모두)

**Claude Code — 플러그인으로(권장)**

```text
/plugin marketplace add Lex6won/lex6-design-skill
/plugin install lex6-design-skill@lex6
```

셸에서는 `claude plugin marketplace add Lex6won/lex6-design-skill` 다음 `claude plugin install lex6-design-skill@lex6`.
저장소가 비공개이면 GitHub에 로그인된 git이 있어야 합니다.

**Claude Code — 스킬 폴더에 직접**

```bash
git clone https://github.com/Lex6won/lex6-design-skill.git ~/.claude/skills/lex6-design-skill
```

**claude.ai** — 릴리스의 `lex6-design-skill-v*.zip`(또는 저장소를 zip으로 받은 것)을 설정의 스킬 올리기에 올립니다.

**그 밖의 AI(ChatGPT·Gemini·Cursor·Copilot 등)** — `lex6-design-guide.html` 한 파일을 올리고 안내서의 'AI 요청문'을 붙입니다. 도구별 방법은 [docs/apply-guide.md](docs/apply-guide.md).

- 강조색: 경기도 도정슬로건 지정 색상 "경기 혁신 하늘"(#0084bb)
- 한국어 기준: Pretendard, `word-break: keep-all`, 날짜 "2026. 11. 27.(금)"
- 라이트·다크, 글자 크기 단계(보통·크게·아주 크게), 움직임 줄이기 설정 지원
- 모든 화면 오른쪽 아래에 서명 워드마크 "© 2026 LEX6" 자동 표시(의무, 끄는 방법 없음)
- Lex6 낙관(도장) 벡터 파일 `assets/brand/` — 아이콘·문서·발표 등 어디에든

## 디자인 네 가지

| 이름 | 쓰는 곳 | 특징 | 상태 |
|---|---|---|---|
| **결** | 업무 도구·관리자·일반 웹·앱 | 흰 바탕, 쿨 그레이, 혁신 하늘 하나만 강조, 1px 괘선 | 표준 |
| **공** | 공공 서비스 포털 | 로열 블루→바이올렛 그라데이션 알약 버튼, 흰 판 카드, 남색 표 머리 | 시안 |
| **포털** | 서비스 포털(klocal 계열) | 흰 큰 판, 밝은 파랑 버튼·사이드바, 하늘 계열 면, 라임 선택 | 시안 |
| **브루** | 시민 안내·홍보·모집 | 만화 패널: 크림 바탕, 분홍·하늘·노랑 띠 카드, 각진 네모, 창 제목 띠 | 시안 |

**업무앱 화면**

![네 디자인의 업무앱 화면](docs/images/designs-webapp.png)

**모바일 앱**

![네 디자인의 모바일 앱 화면](docs/images/designs-mobile.png)

**다크 모드** — 네 디자인 모두 라이트·다크를 지원하고, 글자·버튼 크기를 보통·크게·아주 크게로 바꿀 수 있습니다.

![네 디자인의 다크 모드](docs/images/designs-dark.png)

공·포털·브루는 `variants.css`를 더 불러오고 `<html data-style="gong">`·`"portal"`·`"bru"`를 달면 됩니다.

## 한 파일 안내서

`lex6-design-guide.html` 하나에 표준 전체가 들어 있습니다. 완성 화면 시안(토큰·컴포넌트, 폼·도구, 웹 랜딩, 웹 업무앱, 모바일 앱 × 결·공·포털·브루 × 라이트·다크 × 크기 3단계)과 안내(AI 요청문·부품 마크업·규칙·서명·적용법·원본 파일), 네 디자인 나란히 보기까지 한 파일입니다. 브라우저로 열어 보고, ChatGPT·Claude·Gemini·코딩 도구 등 어떤 AI에든 이 파일을 올린 뒤 안내서의 'AI 요청문'을 붙이면 됩니다.

![한 파일 안내서의 첫 화면](docs/images/guide.png)

## 미리 보기

브라우저로 바로 엽니다(설치 없음).
- `preview.html` — 결 시안 다섯 화면(토큰·컴포넌트 / 폼·도구 / 웹 랜딩 / 업무앱 / 모바일 앱)
- `variants.html` — 같은 화면을 결·공·포털·브루로 바꿔 보는 비교 시안
- `compare.html` — 네 디자인을 같은 화면·테마·크기로 한 번에 나란히 보기

## 가장 빠른 시작 (HTML)

```html
<html lang="ko">
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
  <link rel="stylesheet" href="design/tokens.css">
  <link rel="stylesheet" href="design/components.css">
  <!-- 공·포털·브루를 쓸 때만: <link rel="stylesheet" href="design/variants.css"> -->
</head>
<body>
  <button class="btn btn-primary">요청 보내기</button>
  <script src="design/components.js"></script>
</body>
</html>
```

## 폴더

| 경로 | 내용 |
|---|---|
| `tokens.css` | **정본.** 색·글꼴·간격·모서리·움직임·크기 단계·서명 |
| `components.css` / `components.js` | 부품 모양 / 동작(`data-ds` 속성, 의존성 없음) |
| `variants.css` | 공·포털·브루 값(시안) |
| `tokens.ts` / `tailwind-preset.js` | React Native·Tailwind용 |
| `SKILL.md`, `references/` | 규칙 전체(Claude 스킬 형식), 부품·웹·앱·연결법 |
| `integrations/` | ChatGPT·Claude 프로젝트·AGENTS.md·Cursor·Copilot용 규칙 파일 |
| `assets/brand/` | 서명 워드마크·낙관 SVG(벡터)·PNG·PDF |
| `tools/` | 넘침 점검(`layout-audit.html`), 동작 테스트, 비교 시안 생성, 배포 묶음 만들기 |
| `docs/apply-guide.md` | **도구별 적용 방법** |
| `examples/` | 표준 부품만으로 만든 예시(카드뉴스) |
| `docs/images/` | 이 README의 디자인 이미지 |

## 적용 방법

Claude(claude.ai·Claude Code), ChatGPT, Gemini, Codex, Cursor, GitHub Copilot에 넣는 방법은 [docs/apply-guide.md](docs/apply-guide.md)에 있습니다.

## 고친 뒤 할 일

```bash
python -I tools/build-variants.py          # 결 시안을 고쳤으면 비교 시안 다시 만들기
python -I tools/package.py <폴더>          # 도구별 규칙 파일과 압축 파일 다시 만들기
```
그다음 `tools/layout-audit.html`과 `tools/preview-test.html`을 브라우저로 열어 넘침 0건, 테스트 통과를 확인합니다.

© 2026 Lex6
