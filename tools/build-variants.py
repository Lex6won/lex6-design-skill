# -*- coding: utf-8 -*-
"""결 변주 비교 시안(variants.html)을 원래 결 시안(preview.html)에서 만든다.

preview.html의 다섯 화면(토큰·컴포넌트 / 폼·도구 / 웹·랜딩 / 웹·업무앱 / 모바일 앱)을 그대로 두고
  - variants.css(관제형·네오브루탈리즘 값)를 불러오고
  - 도구막대에 '디자인' 전환(결 · ① 관제형 · ② 네오브루탈리즘)을 넣고
  - 화면 위에 '이 디자인에서 바뀐 값' 설명을 넣는다.
결 시안을 고친 뒤 이 스크립트를 다시 돌리면 비교 시안도 같이 맞춰진다.

  python -I tools/build-variants.py
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "preview.html"
OUT = ROOT / "variants.html"

DIFF = """
<div class="vx-diffs">
  <details class="card vx-diff" data-for="gyeol" open>
    <summary>결 <small>비교 기준. 결 표준 그대로 · 업무 도구·관리자·일반 웹·앱</small></summary>
    <div class="vx-grid">
      <div><b>바탕</b><span>흰 바탕 + 파랑 기운의 쿨 그레이</span></div>
      <div><b>강조</b><span><em>혁신 하늘 하나</em>. 주요 버튼은 진한 단계 #0077a8</span></div>
      <div><b>구조</b><span>1px 옅은 괘선, 그림자는 떠 있는 것만, 상태는 아이콘 모서리 점</span></div>
      <div><b>글자</b><span>Pretendard(없으면 Inter + Noto Sans KR), 본문 17px</span></div>
      <div><b>크기</b><span>위 '크기'로 <em>보통·크게·아주 크게</em> — 글자와 버튼·입력칸이 함께 커짐(세 디자인 공통)</span></div>
      <div><b>테마</b><span>라이트·다크</span></div>
    </div>
  </details>
  <details class="card vx-diff" data-for="gong" open hidden>
    <summary>공 <small>친근한 공공 서비스 포털 · klocal 정책서랍 + 보안 게이트 포털 + 학습 앱 참고 이미지</small></summary>
    <div class="vx-grid">
      <div><b>글꼴</b><span><em>Noto Sans KR</em>(화면에서 오래 읽어도 편한 고딕), 제목 800</span></div>
      <div><b>바탕</b><span>푸른 바탕 위 흰 판, 랜딩 히어로는 <em>하늘 그라데이션</em></span></div>
      <div><b>주요 버튼</b><span><em>공정 파랑 → 혁신 하늘 그라데이션 알약</em>, 아주 큰 버튼엔 화살표</span></div>
      <div><b>카드</b><span><em>흰 판 + 옅은 테두리 + 푸른 그림자</em> 한 가지. 색은 남색·하늘만, 상태색은 상태에만</span></div>
      <div><b>아이콘</b><span>옅은 하늘 동그라미 한 가지. <em>모서리 점 대신 상태가 있을 때만 원 색으로</em></span></div>
      <div><b>공공 느낌</b><span><em>남색 표 머리</em>, 남색 선택 알약, 왼쪽 색 띠 안내</span></div>
      <div><b>테마</b><span>라이트·다크 모두</span></div>
    </div>
  </details>
  <details class="card vx-diff" data-for="bru" open hidden>
    <summary>브루 <small>네오브루탈리즘(각진형) · 시민 안내·홍보·모집</small></summary>
    <div class="vx-grid">
      <div><b>주조색</b><span><em>노랑</em> — 선택됨·현재 위치·수치 띠·표 머리·요약 카드, 바탕도 옅은 노랑</span></div>
      <div><b>강조색</b><span><em>핑크</em> — 주요 버튼·형광펜·지금 단계</span></div>
      <div><b>그 밖</b><span>안내 하늘 청록, 완료 초록(경기 색 계열), 주의 주황, 위험 다홍</span></div>
      <div><b>글꼴</b><span>제목·본문 모두 <em>Space Grotesk + Noto Sans KR</em>(제목은 굵게), 숫자 Space Mono</span></div>
      <div><b>모양</b><span>모서리 0, 2.5px 먹선, 딱딱한 그림자, 점무늬 바탕</span></div>
      <div><b>UI</b><span>폴더 탭, 화살표 단계, 칸 쪽 번호, 색 그림자 보조 버튼</span></div>
      <div><b>테마</b><span>라이트·다크 모두</span></div>
    </div>
  </details>
</div>
"""

CSS = """
<script>
/* 첫 화면을 그리기 전에 디자인을 정한다. 늦게 바꾸면 결 모양이 잠깐 보였다가 바뀐다 */
(function () {
  var r = document.documentElement, S = ["gyeol", "gong", "bru"], s = null, t = null;
  try { s = new URLSearchParams(location.search).get("style"); if (S.indexOf(s) < 0) s = localStorage.getItem("vx-style"); t = localStorage.getItem("ds-theme"); } catch (e) {}
  if (S.indexOf(s) < 0) s = "gyeol";
  var z = null; try { z = new URLSearchParams(location.search).get("size") || localStorage.getItem("ds-size"); } catch (e) {}
  if (z === "lg" || z === "xl") r.setAttribute("data-size", z);
  r.setAttribute("data-style", s);
  if (t === "light" || t === "dark") r.setAttribute("data-theme", t);
})();
</script>
<style>
  /* 비교 시안 전용: 디자인 전환과 '바뀐 값' 설명 */
  .vx-diffs { max-width: var(--page-max); margin-inline: auto; padding-top: 20px; }
  .vx-diff { padding: 16px 20px; }
  .vx-diff summary { cursor: pointer; font-weight: 700; list-style: none; display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 10px; }
  .vx-diff summary::-webkit-details-marker { display: none; }
  .vx-diff summary small { font-weight: 500; font-size: 13px; color: var(--text-3); }
  .vx-diff summary::after { content: "펼치기"; margin-left: auto; font-size: 12px; font-weight: 500; color: var(--text-3); }
  .vx-diff[open] summary::after { content: "접기"; }
  .vx-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 0 24px; margin-top: 10px; font-size: 13px; line-height: 20px; }
  .vx-grid div { display: grid; grid-template-columns: 64px minmax(0, 1fr); gap: 10px; padding-block: 7px; border-top: 1px solid var(--line); }
  [data-style="bru"] .vx-grid div { border-top-color: rgba(19, 21, 27, 0.18); }
  .vx-grid b { color: var(--text-3); font-weight: 600; }
  .vx-grid span { color: var(--text-2); }
  .vx-grid em { font-style: normal; color: var(--text-1); font-weight: 600; }
  .view { padding-top: 24px; }
</style>
"""

STYLE_TABS = """<div class="tool-group"><span>디자인</span>
      <div class="segmented" role="tablist" id="styleTabs" aria-label="디자인">
        <button role="tab" data-style-set="gyeol">결</button>
        <button role="tab" data-style-set="gong">공</button>
        <button role="tab" data-style-set="bru">브루</button>
      </div>
    </div>
    <div class="tool-group"><span>테마</span>"""

SCRIPT = """
<script>
/* 비교 시안 전용: 디자인 전환. 테마(시스템·라이트·다크)는 세 디자인 모두 같은 '테마' 버튼을 따른다 */
(function () {
  var root = document.documentElement, KEY = "vx-style", STYLES = ["gyeol", "gong", "bru"];
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
  function repaint() {
    var cs = getComputedStyle(root);
    document.querySelectorAll("#swatches .sw code").forEach(function (c) { var n = c.textContent.split(" ")[0]; c.textContent = n + " " + cs.getPropertyValue(n).trim(); });
  }
  function apply(s) {
    if (STYLES.indexOf(s) < 0) s = "gyeol";
    store(KEY, s);
    root.setAttribute("data-style", s);
    document.querySelectorAll("#styleTabs button").forEach(function (b) { b.setAttribute("aria-selected", String(b.getAttribute("data-style-set") === s)); });
    document.querySelectorAll(".vx-diff").forEach(function (d) { d.hidden = d.getAttribute("data-for") !== s; });
    requestAnimationFrame(repaint);
  }
  document.querySelectorAll("#styleTabs button").forEach(function (b) { b.addEventListener("click", function () { apply(b.getAttribute("data-style-set")); }); });
  document.querySelectorAll("#themeTabs button").forEach(function (b) { b.addEventListener("click", function () { requestAnimationFrame(repaint); }); });
  if (window.matchMedia && window.matchMedia("(max-width: 760px)").matches) document.querySelectorAll(".vx-diff").forEach(function (d) { d.open = false; });
  apply(root.getAttribute("data-style"));
})();
</script>
"""


def must(s, old, new, count=1):
    n = s.count(old)
    if n != count:
        sys.exit("preview.html 구조가 바뀌어 찾지 못했습니다(%d곳): %s" % (n, old[:60]))
    return s.replace(old, new)


def main():
    s = SRC.read_text(encoding="utf-8")
    s = must(s, "<title>결 디자인 표준</title>", "<title>결 변주 시안</title>")
    s = must(s, "Noto+Sans+KR:wght@400..700", "Noto+Sans+KR:wght@400..900&family=Space+Grotesk:wght@400..700&family=Space+Mono:wght@400;700")
    s = must(s, '<link rel="stylesheet" href="components.css">', '<link rel="stylesheet" href="components.css">\n<link rel="stylesheet" href="variants.css">' + CSS)
    s, n = re.subn(r'결 디자인 표준 <small>[^<]*</small>', '결 · 공 · 브루 <small>같은 화면을 세 디자인으로</small>', s)
    if n != 1:
        sys.exit("도구막대 이름을 찾지 못했습니다")
    s = must(s, '<div class="tool-group"><span>테마</span>', STYLE_TABS)
    s = must(s, '<main class="wrap">', '<main class="wrap">' + DIFF)
    s = s.rstrip() + "\n" + SCRIPT
    OUT.write_text(s, encoding="utf-8", newline="")
    print("만들었습니다:", OUT)


if __name__ == "__main__":
    main()
