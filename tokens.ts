/**
 * design-standard(결) 토큰 v1.8 (2026-12-04) — React Native / Expo / JS용
 * 정본은 tokens.css. 값을 바꾸면 이 파일도 같이 맞춘다.
 */
const palette = {
  light: {
    bg: "#ffffff",
    bgSubtle: "#f7f8fb",
    surface: "#ffffff",
    surfaceMuted: "#eef0f6",
    surfaceRaised: "#ffffff",
    surfaceInverse: "#15171d",
    text1: "#13151b",
    text2: "#525769",
    text3: "#6b7186",
    textDisabled: "#9fa5ba",
    textOnAccent: "#ffffff",
    textAccent: "#0077a8",
    textInverse: "#f2f4fa",
    line: "rgba(12, 41, 126, 0.10)",
    lineStrong: "rgba(12, 26, 105, 0.18)",
    accent: "#0084bb",
    accentStrong: "#0084bb",
    accentHover: "#00658f",
    accentSoft: "#e8f4f9",
    accentSoftFg: "#00658f",
    success: "#46781d",
    successSoft: "rgba(107, 185, 45, 0.14)",
    warning: "#b45309",
    warningSoft: "rgba(245, 158, 11, 0.12)",
    danger: "#e11d48",
    dangerSoft: "rgba(244, 63, 94, 0.08)",
    scrim: "rgba(3, 6, 13, 0.45)",
    controlOff: "#c2c6d7",
  },
  dark: {
    bg: "#101216",
    bgSubtle: "#14161b",
    surface: "#1a1c23",
    surfaceMuted: "#23252d",
    surfaceRaised: "#23252d",
    surfaceInverse: "#0a0b0e",
    text1: "#f2f4fa",
    text2: "#979fb9",
    text3: "#828aa3",
    textDisabled: "#4b546b",
    textOnAccent: "#ffffff",
    textAccent: "#3eb0e0",
    textInverse: "#f2f4fa",
    line: "rgba(186, 192, 239, 0.10)",
    lineStrong: "rgba(185, 201, 247, 0.20)",
    accent: "#0084bb",
    accentStrong: "#0084bb",
    accentHover: "#00658f",
    accentSoft: "rgba(0, 132, 187, 0.20)",
    accentSoftFg: "#8fd0ee",
    success: "#6bb92d",
    successSoft: "rgba(107, 185, 45, 0.16)",
    warning: "#fbbf24",
    warningSoft: "rgba(251, 191, 36, 0.14)",
    danger: "#fb7185",
    dangerSoft: "rgba(251, 113, 133, 0.14)",
    scrim: "rgba(0, 0, 0, 0.6)",
    controlOff: "#3a4152",
  },
} as const;

export const tokens = {
  // 서명: 모든 화면 오른쪽 아래에 반투명하게 항상 둔다(웹은 components.css가 자동으로 넣는다)
  // RN 예: <Text pointerEvents="none" style={{ position: "absolute", right: 16, bottom: insets.bottom + 12, fontSize: 11, opacity: 0.55, color: c.text3 }}>{tokens.signature}</Text>
  signature: "© 2026 Lex6",
  color: palette,
  font: {
    sans: "Pretendard",
    mono: "JetBrains Mono",
    weight: { regular: "400", medium: "500", semibold: "600", display: "500" } as const,
  },
  /** [fontSize, lineHeight, letterSpacing(px, 크기 기준 계산값)] */
  type: {
    caption: { fontSize: 12, lineHeight: 16 },
    sm: { fontSize: 14, lineHeight: 22 },
    body: { fontSize: 16, lineHeight: 26 },
    lg: { fontSize: 18, lineHeight: 30 },
    h4: { fontSize: 20, lineHeight: 28, letterSpacing: -0.4, fontWeight: "600" },
    h3: { fontSize: 24, lineHeight: 32, letterSpacing: -0.48, fontWeight: "600" },
    appTitle: { fontSize: 30, lineHeight: 38, letterSpacing: -0.9, fontWeight: "600" },
    display: { fontSize: 36, lineHeight: 46, letterSpacing: -1.08, fontWeight: "500" },
  },
  space: { 1: 4, 2: 8, 3: 12, 4: 16, 5: 20, 6: 24, 8: 32, 10: 40, 12: 48, 16: 64 } as const,
  radius: { xs: 4, sm: 6, md: 8, lg: 12, xl: 16, "2xl": 24, full: 999 } as const,
  size: { touch: 44, tabbar: 56, row: 56, input: 48, button: 48, gutter: 20 } as const,
  motion: { fast: 150, base: 200, slow: 300, count: 800, stagger: 40 } as const,
  // 크기 단계(글자·버튼·입력칸). 앱 설정의 '글자 크기'로 md·lg·xl 중 하나를 고른다
  size: {
    md: { body: 17, ui: 15, hint: 14, control: 44, controlSm: 36, controlLg: 52, controlXl: 64, controlFont: 16, check: 20 },
    lg: { body: 18, ui: 16, hint: 15, control: 48, controlSm: 40, controlLg: 56, controlXl: 68, controlFont: 17, check: 22 },
    xl: { body: 20, ui: 18, hint: 17, control: 54, controlSm: 44, controlLg: 62, controlXl: 74, controlFont: 19, check: 24 },
  } as const,
  // 스프링은 RN Animated.spring({ damping: 14, stiffness: 180 }) 정도로 맞춘다(넘침 약 9%)
} as const;

export type ColorScheme = keyof typeof palette;
export type Palette = (typeof palette)[ColorScheme];
