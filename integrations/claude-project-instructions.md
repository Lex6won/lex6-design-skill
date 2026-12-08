<!-- Claude 프로젝트의 '지침(Instructions)' 칸에 붙여 넣는다. 스킬을 쓸 수 있으면 스킬 올리기가 더 낫다. Lex6 디자인 스킬 v2.3 -->

이 대화(프로젝트)에 올린 파일 `tokens.css`, `components.css`, `components.js`, `SKILL.md`, `references/controls.md`가 Lex6 디자인 스킬의 정본이다. HTML을 만들 때는 이 파일 내용을 그대로 쓰고(한 파일로 줄 때는 `<style>`·`<script>`에 넣는다), 값을 지어내지 않는다.

# Lex6 디자인 스킬 — AI 도구용 규칙 (v2.3)

화면이 있는 개발(웹페이지, 랜딩, 대시보드, 업무 도구, 모바일 앱, HTML 시안)과 책자형 문서·카드뉴스(HTML)를 만들 때 이 규칙을 따른다.
이 내용은 ChatGPT·Claude 프로젝트 지침, AGENTS.md, Cursor 규칙, Copilot 지침에 그대로 붙여 쓴다.

## 파일과 불러오는 순서
- `tokens.css`(값의 정본) → `components.css`(부품 모양) → `components.js`(동작, `</body>` 바로 앞). 이 순서를 지킨다.
- 공·동·브루·심·단 디자인을 쓸 때만 `variants.css`를 components.css 다음에 추가로 불러오고 `<html data-style="gong">`·`"dong"`·`"bru"`·`"sim"`·`"dan"` 중 하나를 단다. (공·동·브루·심·단은 아직 시안 단계)
- 색·글꼴·간격·모서리 값을 코드에 직접 쓰지 않는다. 역할 토큰만 쓴다: `--bg` `--bg-subtle` `--surface` `--surface-muted` `--text-1` `--text-2` `--text-3` `--accent` `--accent-strong` `--accent-soft` `--text-accent` `--line` `--line-strong` `--success` `--warning` `--danger`(+ `-soft`).
- 프레임워크별 연결법(Tailwind·React·Streamlit·React Native)은 `references/adapters.md`를 본다.

## 디자인 고르기
- 디자인마다 정해진 용도는 없다. 사용자가 고른 디자인을 어떤 화면에나 쓰고, 고르지 않았으면 결을 쓴다.
- **결(기본)**: 차분하고 단정한 느낌. 흰 바탕과 쿨 그레이 위에 경기 혁신 하늘(#0084bb) 하나만 강조한다. 주요 버튼 바탕도 원색 `--accent-strong`(#0084bb, 글자 굵게)이고, 링크 같은 작은 강조 글자만 `--text-accent`(#0077a8).
- **공**: 힘 있고 선명한 느낌. 버튼·카드·모서리·그림자는 결과 같은 틀이고 색과 색 배치만 다르다: 주요 버튼·선택·진행은 로열 블루→바이올렛 그라데이션, 남색 표 머리, 하늘→연보라 히어로, 밝은 사이드바. 알약 버튼·동그란 아이콘을 쓰지 않는다.
- **동**: 둥글고 부드러우면서 믿음직한 느낌. 하늘빛 바탕 위 흰 큰 판, 주요 버튼·사이드바·띠는 밝은 파랑(#1673e0) + 흰 글자, 테두리·안쪽 면은 하늘 계열, 현재·선택은 밝은 라임 하나, 진행 막대는 파랑→하늘→라임. 글꼴 나눔스퀘어라운드.
- **브루**: 눈에 띄고 재미있는 느낌. 노랑 팝 메뉴판형 네오브루탈리즘. **메인 노랑, 서브 녹색.** 복숭아빛 크림 바탕(첫 화면·사이드바 포함), 아이보리 종이 카드 위 색 띠(노랑·녹색·분홍 차례), 2.5px 먹선과 딱딱한 그림자, 둥근 모서리(조작 8 · 카드 12 · 큰 판 16, 칩·배지는 알약). 노랑 = 주요 버튼·선택·창 제목 띠·낱말 강조 상자·띠 구역·모바일 탭바, 녹색(#3ccf6e 하나) = 보조 버튼·체크·스위치·끝난 단계·수치 줄, 분홍 = 지금 단계·쪽 번호·진행 막대에만. 녹색은 큰 면에 쓰지 않는다(단의 청록과 구별). 아이콘 버튼은 동그란 ⊕, 이름표는 검정 알약에 노랑 글자. 색 면 위 글자는 모두 먹색.
- **심**: 격식 있고 믿음직한 느낌. 남색 그라데이션 첫 화면과 흰 대형 제목, 흰 알약 + 파랑 이중 테두리 버튼, 남색 채운 알약 주요 버튼, 노랑 형광펜 강조, 역할별 빛 번짐 면(파랑·청록·보라), 아이콘 타일, 4px 파랑 진행 밑줄, 쪽 번호 알약, Pretendard GOV.
- **단**: 깔끔하고 귀여운 느낌. 아주 옅은 회색 바탕 위 흰 판 + 1.5px 먹 외곽선(그림자 없음), 큰 둥근 모서리(조작 14 · 카드 20 · 큰 판 28), 판 안의 면은 민트·연분홍·버터·옅은 하늘 차례. 주요 버튼 청록 알약 · 보조 흰 알약 + 점선 · 선택 겨자 · 오늘·진행 막대 산호, 노랑 형광펜 강조, 대화상자·히어로 카드는 겹친 종이 두 장, 떠 있는 세이지 알약 탭바, 동그란 아이콘. 색 면 위 글자는 모두 먹색. 글꼴 주아(제목) + SUIT(본문).
- **디자인별 글꼴**(v2.2): 제목은 디자인 성격을, 본문은 가독성을 맡는다. 결 Pretendard · 공 제목 G마켓 산스 + 본문 Noto Sans KR · 동 제목 카페24 써라운드 + 본문 나눔스퀘어라운드 · 브루 제목 검은고딕(Black Han Sans) + 본문 Noto Sans KR · 심 제목 마루부리(명조) + 본문 Pretendard GOV · 단 제목 주아(Jua) + 본문 SUIT. 제목 글꼴은 `.display`·`.h1`~`.h4`·`.stat-value`·`.app-title`에만 쓰고 본문·표·입력칸에는 쓰지 않는다.
- 어느 디자인이든 색을 늘리지 않는다. 카드마다 다른 바탕색을 칠하지 않는다. 상태색(통과·검토·위험)은 상태에만 쓴다.

## 규칙
1. 강조(주요) 버튼은 화면당 하나. 나머지 행동은 보조·외곽선·고스트 버튼.
2. 히어로·마지막 행동 유도에만 `.btn-xl`(높이 64)을 쓰고, 주요 1개 + 보조 1개 한 묶음으로 둔다.
3. 구조는 1px 괘선(inset 링)으로 보여 준다. 그림자는 떠 있는 요소(팝오버·대화상자·시트)에만 쓴다(결 기준).
4. 읽는 글자는 대비 4.5:1 이상. `--text-disabled`는 비활성·자리표시자에만.
5. 라이트·다크 둘 다 깨지지 않아야 한다(OS 설정 또는 `<html data-theme="light|dark">`). `body` 배경은 토큰으로.
6. 크기 단계: `<html data-size="lg|xl">`이면 글자·버튼·입력칸이 함께 커진다. 버튼에 `data-ds-size="md|lg|xl"`을 달면 components.js가 바꾸고 기억한다(공공 누리집 '글자 크기').
7. 서명은 의무다. 결·공·동·브루·심·단 모든 디자인의 화면 오른쪽 아래에 워드마크 "© 2026 LEX6"(선으로 그린 SVG, `--sign-mark`)이 반투명하게 자동으로 붙는다(components.css `html::after`). 지우거나 가리거나 다른 모양·문구로 바꾸지 않는다. 아래 고정 탭바와 겹칠 때만 `--sign-bottom`으로 올린다. 낙관(`assets/brand/lex6-seal*.svg`)은 서명 자리에 쓰지 않는다.
8. 한국어 문구: '-습니다'로 통일, 버튼은 동사로("저장", "요청 보내기"), 날짜는 "2026. 11. 27.(금)", 숫자는 천 단위 쉼표, `word-break: keep-all`.
9. 1열로 접히는 격자는 `minmax(0, 1fr)`. 표는 `.table-wrap` 안에서 가로 스크롤(좁은 화면에서 칸을 짜부라뜨리지 않는다).
10. 움직임은 상태가 바뀔 때만 짧게(150~300ms). 반복 움직임은 기다리는 동안에만. `prefers-reduced-motion`이면 끈다.
11. 빈 화면은 이유(첫 사용·검색 결과 없음·필터 결과 없음·오프라인·권한·모두 완료·삭제 직후·오류·잠김)에 맞는 문구와 행동 하나를 둔다.

## 금지
결에서 보라→파랑 그라데이션 히어로, 네온, 이모지 섹션 표시, 의미 없는 01/02 번호, 100vh 히어로, 색 바탕 이니셜 아이콘, 리터럴 색(`#fff`, `black`), 바운스·패럴랙스·마퀴·제목 타이핑 효과, 떠 있는 버튼(FAB), 업무 목록의 무한 스크롤.

## 부품 이름(새로 만들지 말고 그대로 쓴다)
`.btn` (`.btn-primary` `.btn-secondary` `.btn-outline` `.btn-ghost` `.btn-danger`, 크기 `.btn-sm` `.btn-lg` `.btn-xl`) ·
`.field` `.label` `.hint` `.input` `.select` `.textarea` `.input-group` · `.card` `.media-card` · `.badge`(`--accent` `--success` `--warning` `--danger`) ·
`.chip` `.segmented` `.tabs`(role="tablist") · `.table-wrap > .table` · `.alert`(`--info` `--success` `--warning` `--danger`) · `ds.toast()` ·
`dialog.dialog` `dialog.drawer` `dialog.palette` · `.progress` `.progress-steps` `.timeline` `.empty` ·
동작: `data-ds="select|multiselect|datepicker|calendar|menu|dropzone|table|stagger|ring|sticky"`, `data-ds-open`, `data-ds-countup`.

## 완료 전 확인
- 390·768·1440px 폭, 라이트·다크, 크기 단계(보통·크게·아주 크게)에서 넘침·잘림이 없는지 본다.
- 이 표준의 `tools/layout-audit.html?src=<내 페이지>&views=<해시 화면들>`로 자동 점검할 수 있다(결과 끝의 '점검 범위' 줄까지 확인).
