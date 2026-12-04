/**
 * design-standard(결) Tailwind v3 프리셋 v1.0 (2026-11-21)
 * 값은 tokens.css의 CSS 변수를 가리킨다. tokens.css를 전역 CSS에서 먼저 불러올 것.
 * 다크 모드는 tokens.css가 처리하므로 dark: 접두어 없이도 색이 바뀐다.
 */
module.exports = {
  darkMode: ["selector", '[data-theme="dark"]'],
  theme: {
    extend: {
      colors: {
        bg: { DEFAULT: "var(--bg)", subtle: "var(--bg-subtle)" },
        surface: {
          DEFAULT: "var(--surface)",
          muted: "var(--surface-muted)",
          raised: "var(--surface-raised)",
          inverse: "var(--surface-inverse)",
        },
        fg: {
          1: "var(--text-1)",
          2: "var(--text-2)",
          3: "var(--text-3)",
          disabled: "var(--text-disabled)",
          accent: "var(--text-accent)",
          inverse: "var(--text-inverse)",
        },
        "on-accent": "var(--text-on-accent)",
        accent: {
          DEFAULT: "var(--accent)",
          strong: "var(--accent-strong)",
          hover: "var(--accent-hover)",
          soft: "var(--accent-soft)",
          "soft-fg": "var(--accent-soft-fg)",
        },
        line: { DEFAULT: "var(--line)", strong: "var(--line-strong)", dashed: "var(--line-dashed)" },
        success: { DEFAULT: "var(--success)", soft: "var(--success-soft)" },
        warning: { DEFAULT: "var(--warning)", soft: "var(--warning-soft)" },
        danger: { DEFAULT: "var(--danger)", soft: "var(--danger-soft)" },
        "control-off": "var(--control-off)",
        scrim: "var(--scrim)",
      },
      fontFamily: {
        sans: ["var(--font-sans)"],
        display: ["var(--font-display)"],
        serif: ["var(--font-serif)"],
        mono: ["var(--font-mono)"],
      },
      fontSize: {
        caption: ["12px", { lineHeight: "16px" }],
        sm: ["14px", { lineHeight: "22px" }],
        base: ["16px", { lineHeight: "26px" }],
        lg: ["18px", { lineHeight: "30px" }],
        h4: ["20px", { lineHeight: "28px", letterSpacing: "-0.02em", fontWeight: "600" }],
        h3: ["24px", { lineHeight: "32px", letterSpacing: "-0.02em", fontWeight: "600" }],
        h2: ["var(--fs-h2)", { lineHeight: "var(--lh-h2)", letterSpacing: "-0.02em", fontWeight: "600" }],
        h1: ["var(--fs-h1)", { lineHeight: "var(--lh-h1)", letterSpacing: "-0.03em", fontWeight: "500" }],
        display: ["var(--fs-display)", { lineHeight: "var(--lh-display)", letterSpacing: "-0.03em", fontWeight: "500" }],
      },
      borderRadius: {
        xs: "4px",
        sm: "6px",
        md: "8px",
        lg: "12px",
        xl: "16px",
        "2xl": "24px",
      },
      boxShadow: {
        sm: "var(--shadow-sm)",
        md: "var(--shadow-md)",
        lg: "var(--shadow-lg)",
        ring: "inset 0 0 0 1px var(--line)",
        "ring-strong": "inset 0 0 0 1px var(--line-strong)",
        focus: "var(--focus-ring)",
        btn: "var(--btn-highlight)",
      },
      maxWidth: { page: "1440px", content: "1216px", text: "680px" },
      height: { ctl: "var(--ctl-h)", "ctl-sm": "var(--ctl-h-sm)", "ctl-lg": "var(--ctl-h-lg)", "ctl-xl": "var(--ctl-h-xl)" }, // 크기 단계(html[data-size])를 따른다
      spacing: { 18: "72px", 30: "120px", 40: "160px", sidebar: "256px" },
      transitionDuration: { fast: "150ms", DEFAULT: "200ms", slow: "300ms", count: "800ms" },
      transitionTimingFunction: { DEFAULT: "cubic-bezier(0.25, 0.1, 0.25, 1)", out: "cubic-bezier(0.16, 1, 0.3, 1)", spring: "var(--ease-spring)" },
      // 순차 등장·링·단계 등 움직임 부품은 components.css 클래스(.stagger, .ring, .progress-steps …)를 그대로 쓴다
    },
  },
};
