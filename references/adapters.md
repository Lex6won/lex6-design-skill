# 프레임워크별 연결법

원칙: 값은 항상 [tokens.css](../tokens.css)에서 온다. 각 프로젝트에는 **복사본**을 두고(스킬 폴더를 직접 참조하지 않는다), 복사한 파일 맨 위 주석의 버전(v1.0)으로 어느 표준인지 추적한다.

## 1. 순수 HTML / FastAPI + Jinja / 정적 페이지
```
static/css/tokens.css      ← 스킬의 tokens.css 복사
static/css/components.css  ← 스킬의 components.css 복사
static/js/components.js    ← 스킬의 components.js 복사 (달력·선택 상자·메뉴·대화상자 동작)
```
`</body>` 바로 앞에 `<script src="/static/js/components.js"></script>`를 넣는다. 동적으로 추가한 영역은 `ds.init(그 영역)`을 부른다.
```html
<html lang="ko">
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
  <link rel="stylesheet" href="/static/css/tokens.css">
  <link rel="stylesheet" href="/static/css/components.css">
</head>
```
- 폐쇄망·내부망이면 Pretendard woff2를 `static/fonts/`에 두고 `@font-face`로 직접 불러온다. CDN 링크는 지운다.
- 패키지 설치가 필요하면 하네스 정책에 따라 사용자에게 명령을 안내한다(직접 설치하지 않는다).

## 2. Tailwind v3
```js
// tailwind.config.js
module.exports = {
  presets: [require("./design/tailwind-preset.js")], // 스킬의 tailwind-preset.js 복사
  content: ["./src/**/*.{html,js,jsx,ts,tsx}"],
};
```
그리고 전역 CSS 맨 위에 `@import "./tokens.css";`를 넣는다. 프리셋은 CSS 변수를 가리키므로 다크 모드가 자동으로 따라온다.
사용 예: `bg-surface text-fg-1 ring-1 ring-inset ring-line rounded-lg`, `bg-accent-strong text-on-accent rounded-md h-10 px-4`(흰 글자 버튼은 `accent-strong`).

## 3. Tailwind v4
```css
@import "tailwindcss";
@import "./tokens.css";
@theme inline {
  --color-bg: var(--bg);           --color-bg-subtle: var(--bg-subtle);
  --color-surface: var(--surface); --color-surface-muted: var(--surface-muted);
  --color-fg-1: var(--text-1);     --color-fg-2: var(--text-2);  --color-fg-3: var(--text-3);
  --color-accent: var(--accent);   --color-accent-strong: var(--accent-strong);   --color-accent-soft: var(--accent-soft);
  --color-line: var(--line);       --color-line-strong: var(--line-strong);
  --color-success: var(--success); --color-warning: var(--warning); --color-danger: var(--danger);
  --font-sans: var(--font-sans);   --font-mono: var(--font-mono);
  --radius-sm: 6px; --radius-md: 8px; --radius-lg: 12px; --radius-xl: 16px; --radius-2xl: 24px;
}
@custom-variant dark (&:where([data-theme=dark], [data-theme=dark] *));
```

## 4. React / Next.js
- `app/globals.css`(또는 `src/index.css`)에 tokens.css → components.css 순서로 넣는다.
- 테마 전환은 `document.documentElement.dataset.theme = "dark" | "light"`. 지우면 시스템 설정을 따른다.
- 컴포넌트 라이브러리(shadcn/ui 등)를 쓰면, 라이브러리 변수에 역할 토큰을 연결한다. 예: `--primary: var(--accent-strong)`(흰 글자가 올라가므로), `--background: var(--bg)`, `--border: var(--line-strong)`, `--radius: 8px`.

## 5. Streamlit
`.streamlit/config.toml`:
```toml
[theme]
base = "light"
primaryColor = "#0077a8"   # 혁신 하늘(흰 글씨 버튼용 진한 단계)
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f7f8fb"
textColor = "#13151b"
font = "sans serif"
```
더 맞추려면 `st.markdown("<style>…</style>", unsafe_allow_html=True)`로 tokens.css 일부(글꼴, 모서리 8/12, 버튼 높이 40)를 주입한다. 버튼은 `type="primary"`를 한 화면에 하나만 쓴다.
서명은 같은 `<style>` 안에 넣는다(Streamlit은 tokens.css를 통째로 불러오지 않으므로 값을 직접 쓴다).
```css
html::after { content: "© 2026 Lex6"; position: fixed; right: 16px; bottom: 12px; z-index: 999990; font-size: 11px; letter-spacing: .02em; color: #6b7186; opacity: .55; pointer-events: none; user-select: none; }
```

## 6. React Native / Expo
스킬의 `tokens.ts`를 `src/theme/tokens.ts`로 복사한다.
```ts
import { useColorScheme } from "react-native";
import { tokens } from "./theme/tokens";
const scheme = useColorScheme();
const c = scheme === "dark" ? tokens.color.dark : tokens.color.light;
// <View style={{ backgroundColor: c.bg, borderRadius: tokens.radius.lg, padding: tokens.space[6] }} />
```
글꼴은 `expo-font`로 Pretendard를 불러오고, 없으면 시스템 글꼴(iOS는 Apple SD Gothic Neo)을 쓴다.

## 7. Python 데스크톱·보고서(참고)
- matplotlib 차트: 기본 색 `#c2c6d7`, 강조할 값 하나만 `#0084bb`(혁신 하늘), 초록이 필요하면 `#6bb92d`(포용 초록), 격자 `#eef0f6`, 글자 `#525769`, 글꼴 Pretendard.
- HWPX·PPTX 같은 문서는 이 표준의 대상이 아니다. 각 문서 스킬의 기관 양식을 따른다.
