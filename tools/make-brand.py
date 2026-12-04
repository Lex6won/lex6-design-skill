# -*- coding: utf-8 -*-
"""Lex6 서명(워드마크)·낙관 벡터 원본 만들기.

글꼴 없이 선(path)으로만 그려서 어느 컴퓨터·프로그램에서든 같은 모양이다.
  python -I tools/make-brand.py
만드는 것(assets/brand/)
  lex6-wordmark.svg      서명 워드마크 "© 2026 LEX6"(먹색). 화면 서명은 tokens.css의 --sign-mark가 같은 모양을 쓴다
  lex6-seal.svg          낙관(인주색, 글자 부분은 투명하게 뚫림) — 웹·피그마·일러스트레이터
  lex6-seal-solid.svg    낙관(인주색 바탕 + 흰 글자, mask 없음) — 한글·파워포인트처럼 mask를 못 읽는 프로그램
  lex6-seal-mono.svg     낙관(먹색 한 가지, 글자 투명) — 흑백 인쇄·팩스
그리고 tokens.css에 넣을 --sign-mark 값과 가로세로 비율을 출력한다(references/adapters.md 5절 Streamlit 서명도 같은 모양으로 맞춘다).
PNG·PDF는 SKILL.md '서명·낙관 파일' 절의 크롬 명령으로 만든다.
"""
import pathlib
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "brand"

SEAL_RED = "#c43d25"   # 인주색
INK = "#14171f"        # 먹색(결 --text-1)

# 단선 글자. 높이 14, 선(stroke)으로 그린다.
G = {
    "L": (8, "M0 0V14H8"),
    "E": (8, "M8 0H0V14H8M0 7H6.5"),
    "X": (9, "M0 0L9 14M9 0L0 14"),
    "6": (9, "M7.8 1.4C6.9 .5 5.8 0 4.6 0C1.8 0 0 3 0 9.5M0 9.5a4.5 4.5 0 1 0 9 0a4.5 4.5 0 1 0-9 0"),
    "2": (9, "M.4 3.6C.4 1.5 2.2 0 4.5 0S8.6 1.5 8.6 3.6C8.6 5.6 7.2 6.9 5.2 8.4L0 14H9"),
    "0": (9, "M4.5 0C7 0 9 2.6 9 7S7 14 4.5 14 0 11.4 0 7 2 0 4.5 0Z"),
    "©": (14, "M7 0a7 7 0 1 0 0 14a7 7 0 1 0 0-14ZM9.4 5.2A3.1 3.1 0 1 0 9.4 8.8"),
    " ": (5, ""),
}
WORD_TEXT, WORD_TRACK, WORD_STROKE = "© 2026  LEX6", 3.2, 1.5


def word_paths(text, track):
    x, parts = 0.0, []
    for ch in text:
        w, d = G[ch]
        if d:
            parts.append('<path transform="translate(%.2f 0)" d="%s"/>' % (x, d))
        x += w + track
    return "".join(parts), x - track


def wordmark(color):
    paths, w = word_paths(WORD_TEXT, WORD_TRACK)
    vw, vh = w + 2, 16
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-1 -1 %.1f %d">'
           '<g fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round">%s</g></svg>'
           % (vw, vh, color, WORD_STROKE, paths))
    return svg, vw / vh


def seal_letters(stroke_color, width=3):
    def g(ch, x, y, s=0.62):
        return '<path transform="translate(%.2f %.2f) scale(%.2f)" d="%s"/>' % (x, y, s, G[ch][1])
    return ('<g fill="none" stroke="%s" stroke-width="%s" stroke-linecap="square" stroke-linejoin="miter">%s</g>'
            % (stroke_color, width, g("L", 7.6, 6.2) + g("E", 18, 6.2) + g("X", 7.2, 17.2) + g("6", 17.6, 17.2)))


def seal_cutout(color):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><title>Lex6 낙관</title><defs><mask id="lex6-seal-cut" maskUnits="userSpaceOnUse" x="0" y="0" width="32" height="32">'
            '<rect width="32" height="32" fill="#fff"/>%s</mask></defs>'
            '<rect x="1" y="1" width="30" height="30" rx="3" fill="%s" mask="url(#lex6-seal-cut)"/></svg>'
            % (seal_letters("#000"), color))


def seal_solid():
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><title>Lex6 낙관</title>'
            '<rect x="1" y="1" width="30" height="30" rx="3" fill="%s"/>%s</svg>' % (SEAL_RED, seal_letters("#fff")))


def data_uri(svg):
    return "url(\"data:image/svg+xml,%s\")" % urllib.parse.quote(svg, safe=" =:/;,'()-.")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    wm, ratio = wordmark(INK)
    files = {
        "lex6-wordmark.svg": wm,
        "lex6-seal.svg": seal_cutout(SEAL_RED),
        "lex6-seal-solid.svg": seal_solid(),
        "lex6-seal-mono.svg": seal_cutout(INK),
    }
    for name, svg in files.items():
        (OUT / name).write_text(svg + "\n", encoding="utf-8", newline="\n")
        print("만들었습니다:", (OUT / name).relative_to(ROOT).as_posix())
    mask, _ = wordmark("#000")
    print("\n--sign-mark:", data_uri(mask) + ";")
    print("--sign-ratio: %.4f  (가로 = 높이 x 비율)" % ratio)


if __name__ == "__main__":
    main()
