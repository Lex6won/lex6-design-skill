# Lex6 디자인 스킬 (v2.9)

**AI로 만든 화면을 보기 좋고 읽기 쉬운 화면으로 바로 바꿔 주는 디자인 스킬입니다.**
**결·공·동·브루·심·단 여섯 디자인** 가운데 마음에 드는 것을 골라 쓰면 됩니다. 디자인마다 정해진 용도는 없습니다. 업무 도구든, 안내 누리집이든, 카드뉴스든 어떤 화면에나 여섯 디자인을 모두 쓸 수 있습니다.

> **본업이 따로 있는 공무원이 화면까지 만들어야 할 때 편하게 쓰도록 만들었습니다.** 디자인을 따로 배우지 않아도 됩니다. 디자인 하나만 고르면 색·글꼴·간격·버튼이 한꺼번에 맞춰집니다.

![결·공·동·브루·심·단 여섯 디자인의 같은 랜딩 화면](docs/images/designs-landing.png)

## 지자체·공공기관에 맞는 이유

| | 무엇이 들어 있나 |
|---|---|
| **공공 색** | 기본 강조색이 경기도 도정슬로건 지정 색상 '경기 혁신 하늘'(#0084bb)입니다. 강조색은 토큰 한 곳(`tokens.css`)만 바꾸면 우리 기관 색으로 바뀝니다. |
| **한국어 행정 문구** | 문장 끝은 '-습니다', 버튼은 동사("저장", "요청 보내기"), 날짜는 "2026. 11. 27.(금)", 숫자는 천 단위 쉼표. 한글이 낱말 중간에서 끊기지 않게(`keep-all`) 했습니다. |
| **한국 공휴일 달력** | 날짜 고르기·달력 부품에 신정·설날·추석 등 공휴일이 들어 있습니다. |
| **누구나 읽기 쉽게** | 글자 대비 4.5:1 이상, 누르는 영역 44px 이상, 키보드 초점 표시, 움직임 줄이기 설정 대응, 라이트·다크. 공공 누리집처럼 **글자 크기 버튼(보통·크게·아주 크게)** 이 바로 됩니다. |
| **폐쇄망(내부망)에서도** | 외부 라이브러리 없이 CSS·JS 파일 몇 개로 동작합니다. 동작 JS는 외부 통신을 하지 않아, 파일을 복사해 두면 인터넷 없이 씁니다(글꼴 파일만 함께 둡니다). |
| **골라 쓰는 여섯 디자인** | 용도를 정해 두지 않았습니다. 마음에 드는 분위기를 고르면 됩니다. 부품 이름이 같아서 디자인만 바꿔 끼웁니다. |
| **공무원 바이브코딩** | 코딩 도구가 없어도 됩니다. `lex6-design-guide.html` 한 파일을 ChatGPT·Claude·Gemini에 올리면 같은 디자인으로 화면을 만들어 줍니다. 부서마다 다른 AI를 써도 화면이 한 결로 맞춰집니다. |
| **점검 도구 포함** | 화면이 넘치거나 잘리는 곳을 찾는 점검 도구(`tools/layout-audit.html`)와 동작 테스트가 함께 들어 있습니다. |
| **만든 사람 표시** | 모든 화면 오른쪽 아래에 서명 워드마크가 자동으로 붙어, 어느 표준으로 만든 화면인지 알 수 있습니다. |

화면 예시도 공공 업무 기준입니다. 민원 안내 챗봇 점검, 결재 반려 사유, 기안 양식 안내, 부서 선택, 정보공개 구분, 회의실·회의 날짜 같은 실제 업무 문구로 채웠습니다.

### 교재와 보고서에 적용하기

[탐색형 보고서 예시](examples/dashboard.html)는 화면에서 항목을 전환하고 PDF에서는 모든 항목을 펼쳐 비교합니다.

[A4 보고서 예시](examples/report.html)에서 장·절·표 번호, 현재 장을 표시하는 목차, 인쇄용 쪽 번호를 확인할 수 있습니다. [작성 규칙](SKILL.md#보고서와-a4-pdf)

표 제목과 열·행 머리글은 가운데 정렬합니다. 일반 표는 첫 열도 가운데 정렬합니다. 보고서의 첫 열 본문에는 다른 본문과 같은 규칙을 적용합니다. 다른 열은 셀의 실제 너비와 글꼴로 한 줄에 들어가면 가운데, 두 줄 이상이거나 칸을 넘치면 왼쪽 정렬합니다. 도식은 단계 순서대로, 그래프는 첫 노출 때 한 번, 버튼은 누를 때 반응합니다. 인쇄와 움직임 줄이기에서는 정적인 최종 상태를 제공합니다. [작성 방법](SKILL.md#표-정렬과-문서-모션)

## 고르는 대로, 어디에나

디자인은 용도가 아니라 **원하는 느낌**으로 고릅니다.  새로 만들 때 AI가 먼저 묻고, "적용 안 함"도 고를 수 있습니다. 같은 화면이 한 줄만 바꾸면 다른 디자인이 됩니다.

- **차분하고 단정하게** → 결
- **힘 있고 선명하게** → 공
- **둥글고 친근하게** → 동
- **눈에 띄고 재미있게** → 브루
- **격식 있고 믿음직하게** → 심
- **깔끔하고 귀엽게** → 단

바꾸는 방법은 두 가지입니다.
- **AI에게 말로:** "브루 디자인으로 바꿔 줘"
- **코드로:** `<html data-style="bru">` 한 줄

웹 사이트, 업무 도구·대시보드, 모바일 앱, 책자형 문서, 카드뉴스 어디에나 씁니다. 책자형과 카드뉴스도 실제로 만들어 확인했습니다. 예시는 [`examples/card-news.html`](examples/card-news.html)이고, 주소에 `?style=bru`처럼 디자인 이름을 붙여 엽니다.

![같은 카드뉴스를 여섯 디자인으로](docs/images/designs-cardnews.png)

## 그냥 AI가 만든 화면과 무엇이 다른가요

| AI에게 그냥 맡기면 | Lex6 디자인 스킬을 쓰면 |
|---|---|
| 만들 때마다 색·글꼴·버튼이 달라집니다 | 고른 디자인 하나로 화면이 늘 같은 모양입니다 |
| 색이 많고 산만해지기 쉽습니다 | 디자인마다 색을 적게 씁니다. 상태색은 상태에만 씁니다 |
| 글자 대비·크기를 따로 챙기지 않습니다 | 대비 4.5:1 이상, 본문 17px, 누르는 곳 44px, 글자 크기 3단계 |
| 한글이 낱말 중간에서 끊기고 영어식 문구가 섞입니다 | 낱말 단위 줄바꿈, '-습니다' 문구, 날짜 "2026. 11. 27.(금)" |
| 디자인을 바꾸려면 처음부터 다시 만듭니다 | 디자인 이름 하나만 바꾸면 같은 화면이 다른 디자인이 됩니다 |
| 넘치거나 잘린 곳을 눈으로 찾아야 합니다 | 점검 도구가 자동으로 찾아 줍니다 |

## 설치 (한 번에 여섯 디자인 모두)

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
- Lex6 마크(펼친 책 모양 L6) `assets/brand/lex6-mark.svg` — 시안 화면의 로고 자리에 "Lex6 디자인"과 함께 쓰인다

## 디자인 여섯 가지

| 디자인 | 느낌 | 모양 | 글꼴(제목 · 본문) |
|---|---|---|---|
| **결** | 차분·단정 | 흰 바탕, 쿨 그레이, 혁신 하늘 하나만 강조, 1px 괘선 | Pretendard |
| **공** | 힘 있고 선명 | 결과 같은 틀, 색만 다름: 블루→바이올렛 그라데이션 주요 버튼·선택, 남색 표 머리 | G마켓 산스 · Noto Sans KR |
| **동** | 둥글고 친근 | 흰 큰 판, 밝은 파랑 버튼·사이드바, 하늘 계열 면, 라임 선택 | 카페24 써라운드 · 나눔스퀘어라운드 |
| **브루** | 눈에 띄고 재미있게 | 노랑 팝 메뉴판: 메인 노랑·서브 녹색, 크림 바탕, 굵은 먹선·딱딱한 그림자, 둥근 모서리 | 검은고딕 · Noto Sans KR |
| **심** | 격식 있고 믿음직 | 남색 그라데이션 첫 화면, 흰 알약 버튼, 노랑 형광펜, 명조 제목 | 마루부리(명조) · Pretendard GOV |
| **단** | 깔끔하고 귀엽게 | 흰 판 + 가는 먹 외곽선, 파스텔 면, 청록 알약·점선 버튼, 겨자 선택, 노랑 형광펜, 겹친 종이 카드 | 주아 · SUIT |

제목 글꼴은 디자인의 성격을 살리고, 본문은 읽기 쉬운 고딕이 맡습니다. 모두 무료 글꼴(상업 이용 가능)입니다. 결이 표준이고, 나머지 다섯은 시안 단계입니다.

**업무앱 화면**

![여섯 디자인의 업무앱 화면](docs/images/designs-webapp.png)

**모바일 앱**

![여섯 디자인의 모바일 앱 화면](docs/images/designs-mobile.png)

**다크 모드** — 여섯 디자인 모두 라이트·다크를 지원하고, 글자·버튼 크기를 보통·크게·아주 크게로 바꿀 수 있습니다.

![여섯 디자인의 다크 모드](docs/images/designs-dark.png)

공·동·브루·심·단은 `variants.css`를 더 불러오고 `<html data-style="gong">`·`"dong"`·`"bru"`·`"sim"`·`"dan"`을 달면 됩니다.

## 한 파일 안내서

`lex6-design-guide.html` 하나에 표준 전체가 들어 있습니다. 완성 화면 시안(토큰·컴포넌트, 폼·도구, 웹 랜딩, 웹 업무앱, 모바일 앱 × 결·공·동·브루·심·단 × 라이트·다크 × 크기 3단계)과 안내(AI 요청문·부품 마크업·규칙·서명·적용법·원본 파일), 여섯 디자인 나란히 보기까지 한 파일입니다. 브라우저로 열어 보고, ChatGPT·Claude·Gemini·코딩 도구 등 어떤 AI에든 이 파일을 올린 뒤 안내서의 'AI 요청문'을 붙이면 됩니다.

![한 파일 안내서의 첫 화면](docs/images/guide.png)

## 미리 보기

브라우저로 바로 엽니다(설치 없음).
- `preview.html` — 결 시안 다섯 화면(토큰·컴포넌트 / 폼·도구 / 웹 랜딩 / 업무앱 / 모바일 앱)
- `variants.html` — 같은 화면을 결·공·동·브루·심·단으로 바꿔 보는 비교 시안
- `compare.html` — 여섯 디자인을 같은 화면·테마·크기로 한 번에 나란히 보기

## 가장 빠른 시작 (HTML)

```html
<html lang="ko">
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
  <link rel="stylesheet" href="design/tokens.css">
  <link rel="stylesheet" href="design/components.css">
  <!-- 공·동·브루·심·단을 쓸 때만: <link rel="stylesheet" href="design/variants.css"> (공·브루는 Google Fonts Noto Sans KR·Black Han Sans, 단은 Jua도) -->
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
| `variants.css` | 공·동·브루·심·단 값(시안) |
| `tokens.ts` / `tailwind-preset.js` | React Native·Tailwind용 |
| `SKILL.md`, `references/` | 규칙 전체(Claude 스킬 형식), 부품·웹·앱·연결법 |
| `integrations/` | ChatGPT·Claude 프로젝트·AGENTS.md·Cursor·Copilot용 규칙 파일 |
| `assets/brand/` | 서명 워드마크·낙관·Lex6 마크 SVG(벡터)·PNG·PDF |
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
