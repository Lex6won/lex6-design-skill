# 분석 기록: AccessGrid · Refero (2026-11-21)

두 사이트의 원본 HTML·CSS를 받고 헤드리스 크롬으로 1440px·좁은 폭을 캡처해 분석했다. 아래 값은 각 사이트 CSS에서 직접 집계한 것이다.

## 1. AccessGrid — accessgrid.com
- 출처: Land-book 등록작(https://land-book.com/websites/101807-…). Land-book은 자동 접근을 403으로 막아 실제 사이트를 분석했다.
- 성격: NFC 출입 카드를 휴대폰 지갑으로 발급하는 B2B API. 밝은 B2B SaaS 랜딩.
- 기술: Rails + Tailwind + Turbo/Stimulus.

| 항목 | 값 |
|---|---|
| 제목 글꼴 | ABC Diatype 500, `font-feature-settings: "ss01"`, 히어로 64/64, 자간 -0.035em |
| 본문 글꼴 | Inter (Outfit, Source Code Pro도 불러옴) |
| 강조 | `#285df5` / `#3275ff` 하나 |
| 무채색 | `#26262b` 잉크, `#5e5f6b` `#92939e` `#b8b9c1` `#d9d9de`, 면 `#f7f7f8` `#eeeef0` |
| 레이아웃 | `--page-max: 1440px`, `--page-gutter` 112/64/32/24, `--section-space` 160/80/64, `--header-h` 68 |
| 모서리 | 4·6·8·12·16·40 |
| 반응형 | 639 / 767 / 1023px 구간, `prefers-reduced-motion` 9곳 |

시각 장치
- 페이지 양옆 세로 괘선이 끝까지 이어지고, 섹션 경계의 가로선과 만나 표처럼 보인다.
- 80px 점선 정사각 격자를 히어로·변경 이력·마무리 CTA에 반복한다(브랜드명 "Grid"의 시각화).
- 두 톤 제목: 첫 줄 검정, 둘째 줄 파랑 또는 회색.
- 로고 10개를 가는 선으로 나눈 칸에 배치한다.
- 중간의 용도별 탭 섹션 한 곳만 거의 검정 바탕이다.
- 일러스트 없이 카드 템플릿 편집기, 연동 구성도, 점 지구본 같은 제품 화면만 쓴다.
- 구성: 히어로 → 호환 로고 → 선언문 → 3단 장점 → 어두운 탭 → 고객 사례 → 5단계 → 프로토콜 → 연동도 → 수치 4개 → 변경 이력 → CTA → 푸터.

약점(표준에서 고친 점)
- `#92939e` 글자는 흰 바탕 대비가 약 3.05:1이다 → 표준은 메타 글자 하한을 `#6b7186`(4.85:1)으로 정했다.
- API 제품인데 첫 페이지에 코드 예시가 없다.
- 정지 화면에서는 움직임에 의존하는 칸이 비어 보인다 → 표준은 "정지 상태에서 완성" 규칙을 둔다.

## 2. Refero — refero.design/styles/search
- 성격: 웹·iOS UI 레퍼런스 검색 서비스의 스타일 검색 화면(앱형 웹).
- 기술: React SPA(단일 CSS 번들), 글꼴 자체 호스팅.

| 항목 | 값 |
|---|---|
| 글꼴 | `Title`(세리프 제목, 400) · `Base-Variable`(산세리프 200–800) · ui-monospace |
| 라이트 회색 | `#fff #f7f8fb #eef0f6 #dddfea #c2c6d7 #9fa5ba #777d90 #525769 #2d313f #13151b` (파랑 기운) |
| 알파 회색 | `rgba(12,41,126,.071)` 등 파랑 남색 기반 투명도 |
| 다크 회색 | `#101216 #1a1c23 #23242a #2c303b #373e50 #4b546b #6d768e #979fb9 #ced7ee #fff` |
| 역할 이름 | `--fill-base/subtle/muted/moderate/strong`, `--text-primary/secondary/tertiary/quaternary`, `--stroke-*` |
| 의미색 | red `#f43f5e`, yellow `#f59e0b`, green `#10b981` (+ 옅은 알파) |
| 모서리 빈도 | 8(64) · 16(59) · 원(58) · 12(53) · 20(33) · 24(22) |
| 그림자 | `0 1px 3px 0 #0c297e17, 0 0 1px .4px rgba(12,41,126,.031)`, 테두리는 `inset 0 0 0 1px` 링 |
| 유리 | `backdrop-filter: saturate(180%) blur(20px)` |
| 글자 | 16px이 압도적, 자간 -0.02em 기본(-0.015~-0.0325em) |
| 움직임 | `transition: all .2s ease`가 106회 |
| theme-color | 라이트 `#ffffff`, 다크 `#13151A` |

시각 장치
- 왼쪽 사이드바(검정 "New research" 버튼 + 아이콘 메뉴) + 상단 큰 검색창 + 알약 칩 필터.
- 결과는 큰 둥근 타일(약 24px) 카드이고, 제목·설명은 타일 밖 아래에 둔다.
- 브랜드 강조색 없이 거의 검정 잉크와 쿨 그레이만 쓴다. 색은 콘텐츠(스크린샷)가 낸다.
- 로그인 유도·푸터 제목은 세리프 대형 제목("Design Research for the AI era").

## 3. 종합 판단
| 결정 | 근거 |
|---|---|
| 회색은 Refero의 파랑 기운 쿨 그레이 | AccessGrid의 파랑 강조와 색 온도가 맞는다 |
| 강조는 AccessGrid 파랑 하나 | Refero는 강조가 없어 업무 도구의 주요 행동이 약해진다 |
| 마케팅은 AccessGrid 레일 구조, 업무앱은 Refero 셸 | 읽는 페이지와 조작하는 화면의 요구가 다르다 |
| 테두리는 inset 링, 그림자는 떠 있는 것만 | Refero 방식이 레이아웃 흔들림이 없고 더 깔끔하다 |
| 제목은 산세리프 기본, 명조는 선택지 | 한글 세리프 대형 제목은 업무 화면에 무겁다. 편집형 페이지에서만 켠다 |
| 글꼴 Pretendard | Diatype·Base는 유료·비공개이고 한글이 없다. Pretendard는 Inter 라틴 + 본고딕 한글이라 두 사이트 인상을 함께 낸다 |
| 다크 팔레트는 Refero 다크 기반 | 이미 검증된 단계이고 theme-color도 같다 |

캡처 원본(임시): 세션 scratchpad의 `accessgrid/`, `refero/` 폴더. 재부팅하면 지워질 수 있다.
