# -*- coding: utf-8 -*-
"""결 변주 비교 시안 두 개를 원래 결 시안(preview.html)에서 만든다.

1) variants.html — preview.html의 다섯 화면(토큰·컴포넌트 / 폼·도구 / 웹·랜딩 / 웹·업무앱 / 모바일 앱)을 그대로 두고
   - variants.css(공·동·브루 값)를 불러오고
   - 도구막대에 '디자인' 전환(결 · 공 · 동 · 브루 · 심 · 단)을 넣고
   - 화면 위에 '이 디자인에서 바뀐 값' 설명을 넣는다.
   주소 옵션: ?style=gyeol|gong|dong|bru|sim|dan  &theme=light|dark  &size=lg|xl  &embed=1(도구막대·설명 숨김)  #화면
2) compare.html — 여섯 디자인을 같은 화면·테마·크기로 한 번에 나란히 본다(variants.html을 iframe 여섯 개로).

결 시안을 고친 뒤 이 스크립트를 다시 돌리면 비교 시안도 같이 맞춰진다.

  python -I tools/build-variants.py
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "preview.html"
OUT = ROOT / "variants.html"
CMP = ROOT / "compare.html"
STYLES = ["gyeol", "gong", "dong", "bru", "sim", "dan"]

DIFF = """
<div class="vx-diffs">
  <p class="vx-cmp"><a class="btn btn-secondary btn-sm" href="compare.html">여섯 디자인 나란히 보기</a></p>
  <details class="card vx-diff" data-for="gyeol" open>
    <summary>결 <small>비교 기준(결 표준 그대로) · 차분하고 단정한</small></summary>
    <div class="vx-grid">
      <div><b>바탕</b><span>흰 바탕 + 파랑 기운의 쿨 그레이</span></div>
      <div><b>강조</b><span><em>혁신 하늘 원색 #0084bb 하나</em>(주요 버튼도 원색, 링크 글자만 #0077a8)</span></div>
      <div><b>구조</b><span>1px 옅은 괘선, 그림자는 떠 있는 것만, 상태는 아이콘 모서리 점</span></div>
      <div><b>글자</b><span>Pretendard(없으면 Inter + Noto Sans KR), 본문 17px</span></div>
      <div><b>크기</b><span>위 '크기'로 <em>보통·크게·아주 크게</em> — 글자와 버튼·입력칸이 함께 커짐(여섯 디자인 공통)</span></div>
      <div><b>테마</b><span>라이트·다크</span></div>
    </div>
  </details>
  <details class="card vx-diff" data-for="gong" open hidden>
    <summary>공 <small>힘 있고 선명한 · 결과 같은 틀, 블루→바이올렛 색</small></summary>
    <div class="vx-grid">
      <div><b>글꼴</b><span>제목 <em>G마켓 산스</em> + 본문 <em>Noto Sans KR</em>, 제목 800</span></div>
      <div><b>바탕</b><span>푸른 바탕 위 흰 판, 랜딩 히어로는 <em>하늘 그라데이션</em></span></div>
      <div><b>틀</b><span>버튼·카드·입력·모서리·그림자는 <em>결과 같다</em>(v2.5). 다른 것은 색과 그 배치뿐</span></div>
      <div><b>주요 버튼</b><span>결 모양 그대로, 색만 <em>로열 블루 → 바이올렛 그라데이션</em></span></div>
      <div><b>카드</b><span>결과 같은 흰 판. 색은 남색·하늘만, 상태색은 상태에만</span></div>
      <div><b>아이콘</b><span>결과 같은 네모 상자, 바탕을 <em>옅은 하늘·상태색 면</em>으로</span></div>
      <div><b>공공 느낌</b><span><em>남색 표 머리</em>, 그라데이션 선택 표시</span></div>
      <div><b>테마</b><span>라이트·다크 모두</span></div>
    </div>
  </details>
  <details class="card vx-diff" data-for="dong" open hidden>
    <summary>동 <small>둥글고 친근하면서 믿음직한 · 밝은 파랑과 라임</small></summary>
    <div class="vx-grid">
      <div><b>주요 색</b><span><em>밝은 파랑 #1673e0</em> — 주요 버튼·사이드바·띠·현재 단계(흰 글자가 읽히는 가장 밝은 파랑)</span></div>
      <div><b>하늘</b><span>하늘 #3d9bf0·얼음 하늘 #7cc0fa·옅은 하늘 면 — 테두리·초점·막대·안쪽 카드·표 머리</span></div>
      <div><b>녹색</b><span><em>밝은 라임 #cdf86a 하나</em> — 현재 메뉴·고른 칩·태그에 마우스(진녹 버튼은 없앰)</span></div>
      <div><b>판</b><span>하늘빛 바탕 위 <em>흰 큰 판 + 푸른 큰 그림자</em>, 사이드바 버튼은 흰 알약</span></div>
      <div><b>진행</b><span>진행 막대·점수 링은 <em>파랑 → 하늘 → 라임</em></span></div>
      <div><b>글꼴</b><span>제목 <em>카페24 써라운드</em> + 본문 나눔스퀘어라운드. 라벨 700 · 본문 400</span></div>
      <div><b>테마</b><span>라이트·다크(남색 밤하늘) 모두</span></div>
    </div>
  </details>
  <details class="card vx-diff" data-for="bru" open hidden>
    <summary>브루 <small>눈에 띄고 재미있는 · 네오브루탈리즘 노랑 팝 메뉴판</small></summary>
    <div class="vx-grid">
      <div><b>메인 노랑</b><span><em>누르는 것(주요 버튼)</em>·창 제목 띠·낱말 강조 상자·띠 구역·모바일 탭바</span></div>
      <div><b>고른 것</b><span><em>먹 판 + 노랑 글자</em> — 현재 메뉴·칩·탭·세그먼트·선택지(주요 버튼과 색을 겹치지 않는다)</span></div>
      <div><b>서브 녹색</b><span>쨍한 잔디 녹색 하나 — <em>보조 버튼</em>·체크·스위치·끝난 단계·수치 줄(큰 면에는 쓰지 않음)</span></div>
      <div><b>포인트</b><span>분홍은 지금 단계·쪽 번호·진행 막대·점수 링에만, 보라는 아바타·창 점</span></div>
      <div><b>바탕·카드</b><span><em>복숭아빛 크림</em>(첫 화면·사이드바도), 아이보리 종이 + 굵은 먹선 + 딱딱한 그림자, 위 색 띠 <em>노랑 → 녹색 → 분홍</em></span></div>
      <div><b>모양</b><span><em>둥근 모서리</em>(조작 8 · 카드 12 · 큰 판 16, 단보다 작게), 칩·배지·태그는 알약, 동그란 ⊕ 아이콘 버튼</span></div>
      <div><b>글꼴</b><span>제목·큰 숫자 <em>검은고딕</em> + 본문 Noto Sans KR, 쪽 번호 Space Mono</span></div>
      <div><b>테마</b><span>라이트·다크 모두</span></div>
    </div>
  </details>
  <details class="card vx-diff" data-for="sim" open hidden>
    <summary>심 <small>격식 있고 믿음직한 · 남색 그라데이션, 명조 제목, 노랑 형광펜</small></summary>
    <div class="vx-grid">
      <div><b>첫 화면</b><span><em>남색 그라데이션</em> + 오른쪽 아래 파랑 빛, 흰 대형 제목(자간 -0.045em)</span></div>
      <div><b>버튼</b><span>첫 화면은 <em>흰 알약 + 파랑 이중 테두리</em>, 그 밖은 <em>남색 채운 알약</em>, 보조는 흰 면 + 회색 테두리 알약</span></div>
      <div><b>강조</b><span><em>노랑 형광펜</em>, 쪽 번호 알약(옅은 파랑 면 + 파랑 테두리), 업체 색 A 파랑·B 초록·C 황토</span></div>
      <div><b>면</b><span>역할별 <em>빛 번짐 면</em>(파랑·청록·보라), 위에서 빛이 비치는 남색 띠, 흰·회색 구역 번갈아</span></div>
      <div><b>부품</b><span><em>아이콘 타일</em>(흰 반투명 둥근 네모, 고르면 파랑 채움), <em>4px 파랑 진행 밑줄</em> 탭, 보라→파랑 진행 막대</span></div>
      <div><b>모서리·글꼴</b><span>입력 10 · 카드 20 · 큰 판 32 · 버튼 알약, 제목 <em>마루부리(명조)</em> + 본문 Pretendard GOV</span></div>
      <div><b>업무앱</b><span>남색 사이드바(현재 메뉴 파랑 왼쪽 띠), 진한 회색 테두리 입력칸(KRDS)</span></div>
    </div>
  <details class="card vx-diff" data-for="dan" open hidden>
    <summary>단 <small>깔끔하고 귀여운 · 가는 먹선, 파스텔 면, 알약</small></summary>
    <div class="vx-grid">
      <div><b>바탕</b><span>아주 옅은 회색 위 <em>흰 판 + 1.5px 먹 외곽선</em>, 그림자 없음, 큰 둥근 모서리(조작 14 · 카드 20 · 큰 판 28)</span></div>
      <div><b>면</b><span>판 안의 상자는 <em>민트 → 연분홍 → 버터 → 옅은 하늘</em> 차례로</span></div>
      <div><b>버튼</b><span>주요 <em>청록 알약</em> · 보조 <em>흰 알약 + 점선</em> · 외곽선 흰 알약 · 위험 산호, 모두 먹 글자</span></div>
      <div><b>고른 것</b><span>칩·세그먼트·현재 메뉴·쪽 번호·스위치는 <em>겨자</em>, 체크·라디오는 청록, 오늘·고른 날·진행 막대는 <em>산호</em></span></div>
      <div><b>귀여운 장치</b><span><em>노랑 형광펜</em> 강조, 대화상자·히어로 카드는 <em>겹친 종이 두 장</em>, 첫 화면 점선 궤도와 색 점, 떠 있는 세이지 알약 탭바</span></div>
      <div><b>아이콘</b><span>동그라미 + 먹선, 상태는 파스텔 면 색으로</span></div>
      <div><b>글꼴</b><span>제목 <em>주아</em>(동글동글한 제목체) + 본문 <em>SUIT</em></span></div>
      <div><b>테마</b><span>라이트·다크 모두</span></div>
    </div>
  </details>
</div>
"""

CSS = """
<script>
/* 첫 화면을 그리기 전에 디자인·테마·크기를 정한다. 늦게 바꾸면 결 모양이 잠깐 보였다가 바뀐다 */
(function () {
  var r = document.documentElement, S = %s, q = null, s = null, t = null, z = null;
  try { q = new URLSearchParams(location.search); } catch (e) {}
  try {
    s = q && q.get("style"); if (S.indexOf(s) < 0) s = localStorage.getItem("vx-style");
    t = (q && q.get("theme")) || localStorage.getItem("ds-theme");
    z = (q && q.get("size")) || localStorage.getItem("ds-size");
  } catch (e) {}
  if (S.indexOf(s) < 0) s = "gyeol";
  if (z === "lg" || z === "xl") r.setAttribute("data-size", z);
  r.setAttribute("data-style", s);
  if (t === "light" || t === "dark") r.setAttribute("data-theme", t);
  if (q && q.get("embed") === "1") {
    r.classList.add("vx-embed");
    /* 시안 스크립트가 저장값으로 테마·크기를 다시 정하므로, 나란히 보기에서 고른 값을 먼저 적어 둔다 */
    try { if (q.get("theme")) localStorage.setItem("ds-theme", q.get("theme")); localStorage.setItem("ds-size", q.get("size") || "md"); } catch (e) {}
  }
})();
</script>
<style>
  /* 비교 시안 전용: 디자인 전환과 '바뀐 값' 설명 */
  .vx-diffs { max-width: var(--page-max); margin-inline: auto; padding-top: 20px; display: grid; gap: 12px; }
  .vx-cmp { margin: 0; display: flex; justify-content: flex-end; }
  .vx-diff { padding: 16px 20px; }
  .vx-diff summary { cursor: pointer; font-weight: 700; list-style: none; display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 10px; }
  .vx-diff summary::-webkit-details-marker { display: none; }
  .vx-diff summary small { font-weight: 500; font-size: 13px; color: var(--text-3); }
  .vx-diff summary::after { content: "펼치기"; margin-left: auto; font-size: 12px; font-weight: 500; color: var(--text-3); }
  .vx-diff[open] summary::after { content: "접기"; }
  .vx-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 0 24px; margin-top: 10px; font-size: 13px; line-height: 20px; }
  .vx-grid div { display: grid; grid-template-columns: 64px minmax(0, 1fr); gap: 10px; padding-block: 7px; border-top: 1px solid var(--line); }
  [data-style="bru"] .vx-grid div { border-top-color: var(--line-soft); }
  .vx-grid b { color: var(--text-3); font-weight: 600; }
  .vx-grid span { color: var(--text-2); }
  .vx-grid em { font-style: normal; color: var(--text-1); font-weight: 600; }
  .view { padding-top: 24px; }
  /* 나란히 보기 안(iframe)에서는 도구막대와 설명을 숨긴다 */
  .vx-embed .toolbar, .vx-embed .vx-diffs { display: none !important; }
</style>
""" % repr(STYLES).replace("'", '"')

STYLE_TABS = """<div class="tool-group"><span>디자인</span>
      <div class="segmented" role="tablist" id="styleTabs" aria-label="디자인">
        <button role="tab" data-style-set="gyeol">결</button>
        <button role="tab" data-style-set="gong">공</button>
        <button role="tab" data-style-set="dong">동</button>
        <button role="tab" data-style-set="bru">브루</button>
        <button role="tab" data-style-set="sim">심</button>
        <button role="tab" data-style-set="dan">단</button>
      </div>
    </div>
    <div class="tool-group"><span>테마</span>"""

SCRIPT = """
<script>
/* 비교 시안 전용: 디자인 전환. 테마(시스템·라이트·다크)는 여섯 디자인 모두 같은 '테마' 버튼을 따른다 */
(function () {
  var root = document.documentElement, KEY = "vx-style", STYLES = %s, EMBED = root.classList.contains("vx-embed");
  function store(k, v) { if (EMBED) return null; try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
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
""" % repr(STYLES).replace("'", '"')

COMPARE = r"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="author" content="Lex6">
<title>여섯 디자인 비교</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="tokens.css">
<link rel="stylesheet" href="components.css">
<style>
  /* 여섯 디자인 비교: 같은 화면을 결·공·동·브루·심·단으로 나란히. 각 칸은 variants.html을 줄여 띄운 것 */
  body { background: var(--bg); color: var(--text-1); }
  .cmp-bar { position: sticky; top: 0; z-index: var(--z-header); background: var(--glass); -webkit-backdrop-filter: saturate(1.4) blur(14px); backdrop-filter: saturate(1.4) blur(14px); box-shadow: inset 0 -1px 0 var(--line); }
  .cmp-bar-in { padding-block: var(--sp-3); padding-left: max(var(--sp-4), env(safe-area-inset-left, 0px)); padding-right: max(var(--sp-4), env(safe-area-inset-right, 0px));
    display: flex; flex-wrap: wrap; align-items: center; gap: var(--sp-3) var(--sp-5); }
  .cmp-title { display: flex; align-items: baseline; gap: var(--sp-2); margin-right: auto; font-weight: var(--fw-semibold); white-space: nowrap; }
  .cmp-title small { color: var(--text-3); font-weight: var(--fw-regular); font-size: var(--fs-hint); }
  .cmp-ctl { display: flex; align-items: center; gap: var(--sp-2); color: var(--text-3); font-size: var(--fs-hint); }
  .cmp-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--sp-5);
    padding-block: var(--sp-5) var(--sp-16); padding-left: max(var(--sp-4), env(safe-area-inset-left, 0px)); padding-right: max(var(--sp-4), env(safe-area-inset-right, 0px)); }
  .cmp-grid.is-phone { grid-template-columns: repeat(6, minmax(0, 1fr)); }
  .cmp-cell { margin: 0; min-width: 0; display: grid; gap: var(--sp-2); align-content: start; }
  .cmp-cell figcaption { display: flex; flex-wrap: wrap; align-items: baseline; gap: 2px var(--sp-2); }
  .cmp-cell figcaption b { font-size: var(--fs-lg); }
  .cmp-cell figcaption span { color: var(--text-3); font-size: var(--fs-hint); }
  .cmp-cell figcaption a { margin-left: auto; font-size: var(--fs-hint); color: var(--text-accent); }
  .cmp-frame { position: relative; overflow: hidden; height: var(--cmp-h, 72vh); border-radius: var(--r-lg); background: var(--surface); box-shadow: inset 0 0 0 1px var(--line), var(--shadow-sm); }
  .cmp-frame iframe { position: absolute; left: 0; top: 0; border: 0; transform-origin: 0 0; background: var(--surface); }
  @media (max-width: 1100px) { .cmp-grid, .cmp-grid.is-phone { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
  @media (max-width: 760px) { .cmp-grid, .cmp-grid.is-phone { grid-template-columns: minmax(0, 1fr); } .cmp-bar { position: static; } }
</style>
</head>
<body>
<header class="cmp-bar"><div class="cmp-bar-in">
  <div class="cmp-title">여섯 디자인 비교 <small>결 · 공 · 동 · 브루 · 심 · 단</small></div>
  <div class="cmp-ctl"><span>화면</span><div class="segmented" role="tablist" id="cmpView" aria-label="화면">
    <button role="tab" data-v="tokens">토큰·부품</button><button role="tab" data-v="controls">폼·도구</button><button role="tab" data-v="web">랜딩</button><button role="tab" data-v="webapp">업무앱</button><button role="tab" data-v="app">모바일</button></div></div>
  <div class="cmp-ctl"><span>보기</span><div class="segmented" role="tablist" id="cmpDevice" aria-label="보기 폭">
    <button role="tab" data-d="desktop">데스크톱</button><button role="tab" data-d="phone">휴대폰</button></div></div>
  <div class="cmp-ctl"><span>테마</span><div class="segmented" role="tablist" id="cmpTheme" aria-label="테마">
    <button role="tab" data-t="light">라이트</button><button role="tab" data-t="dark">다크</button></div></div>
  <div class="cmp-ctl"><span>크기</span><div class="segmented" role="tablist" id="cmpSize" aria-label="크기">
    <button role="tab" data-z="md">보통</button><button role="tab" data-z="lg">크게</button><button role="tab" data-z="xl">아주 크게</button></div></div>
  <label class="check"><input type="checkbox" id="cmpSync" checked><span>같이 스크롤</span></label>
  <a class="btn btn-secondary btn-sm" href="variants.html">하나씩 크게 보기</a>
</div></header>
<main class="cmp-grid" id="cmpGrid">
  <figure class="cmp-cell" data-style="gyeol"><figcaption><b>결</b><span>차분·단정 · 혁신 하늘 하나, 1px 괘선</span><a data-open>크게 보기</a></figcaption><div class="cmp-frame"><iframe title="결 디자인" loading="eager"></iframe></div></figure>
  <figure class="cmp-cell" data-style="gong"><figcaption><b>공</b><span>힘 있고 선명 · 블루→바이올렛 그라데이션</span><a data-open>크게 보기</a></figcaption><div class="cmp-frame"><iframe title="공 디자인" loading="eager"></iframe></div></figure>
  <figure class="cmp-cell" data-style="dong"><figcaption><b>동</b><span>둥글고 믿음직한 밝은 파랑 · 흰 판, 라임 선택</span><a data-open>크게 보기</a></figcaption><div class="cmp-frame"><iframe title="동 디자인" loading="eager"></iframe></div></figure>
  <figure class="cmp-cell" data-style="sim"><figcaption><b>심</b><span>격식·믿음직 · 남색 그라데이션·노랑 형광펜</span><a data-open>크게 보기</a></figcaption><div class="cmp-frame"><iframe title="심 디자인" loading="eager"></iframe></div></figure>
  <figure class="cmp-cell" data-style="bru"><figcaption><b>브루</b><span>노랑 팝 메뉴판 · 메인 노랑, 서브 녹색, 굵은 먹선</span><a data-open>크게 보기</a></figcaption><div class="cmp-frame"><iframe title="브루 디자인" loading="eager"></iframe></div></figure>
  <figure class="cmp-cell" data-style="dan"><figcaption><b>단</b><span>깔끔·귀여움 · 가는 먹선, 파스텔 면, 알약</span><a data-open>크게 보기</a></figcaption><div class="cmp-frame"><iframe title="단 디자인" loading="eager"></iframe></div></figure>
</main>
<script src="components.js"></script>
<script>
(function () {
  "use strict";
  var st = { v: "web", d: "desktop", t: "light", z: "md" };
  try { var saved = JSON.parse(localStorage.getItem("cmp-state") || "{}"); Object.keys(st).forEach(function (k) { if (saved[k]) st[k] = saved[k]; }); } catch (e) {}
  try { var h = location.hash.slice(1); if (["tokens", "controls", "web", "webapp", "app"].indexOf(h) >= 0) st.v = h; } catch (e) {}
  /* 주소로도 고를 수 있다: ?d=phone&t=dark&z=lg */
  try { var q = new URLSearchParams(location.search); if (q.get("d") === "phone" || q.get("d") === "desktop") st.d = q.get("d"); if (q.get("t") === "light" || q.get("t") === "dark") st.t = q.get("t"); if (["md", "lg", "xl"].indexOf(q.get("z")) >= 0) st.z = q.get("z"); } catch (e) {}
  var grid = document.getElementById("cmpGrid"), cells = Array.prototype.slice.call(grid.querySelectorAll(".cmp-cell"));
  var W = { desktop: 1280, phone: 390 };
  function src(s) { return "variants.html?style=" + s + "&embed=1&theme=" + st.t + "&size=" + st.z + "#" + st.v; }
  function fit() {
    var w = W[st.d];
    cells.forEach(function (c) {
      var fr = c.querySelector(".cmp-frame"), f = fr.querySelector("iframe");
      var k = Math.min(1, fr.clientWidth / w);
      f.style.width = w + "px"; f.style.height = Math.ceil(fr.clientHeight / k) + "px"; f.style.transform = "scale(" + k + ")";
    });
  }
  function mark() {
    [["cmpView", "v"], ["cmpDevice", "d"], ["cmpTheme", "t"], ["cmpSize", "z"]].forEach(function (p) {
      document.querySelectorAll("#" + p[0] + " button").forEach(function (b) { b.setAttribute("aria-selected", String(b.dataset[p[1]] === st[p[1]])); });
    });
    document.documentElement.setAttribute("data-theme", st.t);
  }
  function load(onlyHash) {
    grid.classList.toggle("is-phone", st.d === "phone");
    document.documentElement.style.setProperty("--cmp-h", st.d === "phone" ? "78vh" : "72vh");
    cells.forEach(function (c) {
      var f = c.querySelector("iframe"), s = c.dataset.style, u = src(s);
      c.querySelector("[data-open]").href = "variants.html?style=" + s + "#" + st.v;
      if (onlyHash && f.src) { try { f.contentWindow.location.hash = st.v; f.contentWindow.scrollTo(0, 0); return; } catch (e) {} }
      f.src = u;
    });
    mark(); fit();
    try { localStorage.setItem("cmp-state", JSON.stringify(st)); history.replaceState(null, "", "#" + st.v); } catch (e) {}
  }
  document.addEventListener("click", function (e) {
    var b = e.target.closest("[role=tab]"); if (!b) return;
    var ds = b.dataset;
    if (ds.v) { st.v = ds.v; load(true); } else if (ds.d) { st.d = ds.d; load(false); } else if (ds.t) { st.t = ds.t; load(false); } else if (ds.z) { st.z = ds.z; load(false); }
  });
  /* 같이 스크롤: 한 칸을 내리면 나머지도 같은 비율만큼 내려간다(같은 출처일 때만) */
  var lock = false;
  cells.forEach(function (c) {
    var f = c.querySelector("iframe");
    f.addEventListener("load", function () {
      try {
        var w = f.contentWindow;
        w.addEventListener("scroll", function () {
          if (lock || !document.getElementById("cmpSync").checked) return;
          var de = w.document.documentElement, r = w.scrollY / Math.max(1, de.scrollHeight - w.innerHeight);
          lock = true;
          cells.forEach(function (o) {
            var ow = o.querySelector("iframe").contentWindow; if (ow === w) return;
            try { var od = ow.document.documentElement; ow.scrollTo(0, r * Math.max(0, od.scrollHeight - ow.innerHeight)); } catch (e2) {}
          });
          requestAnimationFrame(function () { lock = false; });
        }, { passive: true });
      } catch (e) {}
    });
  });
  window.addEventListener("resize", fit);
  load(false);
})();
</script>
</body>
</html>
"""


def must(s, old, new, count=1):
    n = s.count(old)
    if n != count:
        sys.exit("preview.html 구조가 바뀌어 찾지 못했습니다(%d곳): %s" % (n, old[:60]))
    return s.replace(old, new)


def main():
    s = SRC.read_text(encoding="utf-8")
    s = must(s, "<title>Lex6 디자인 스킬</title>", "<title>결 변주 시안</title>")
    s = must(s, "Noto+Sans+KR:wght@400..700", "Noto+Sans+KR:wght@400..900&family=Black+Han+Sans&family=Jua&family=Space+Mono:wght@400;700")
    s = must(s, '<link rel="stylesheet" href="components.css">', '<link rel="stylesheet" href="components.css">\n<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-gov-dynamic-subset.min.css">\n<link rel="stylesheet" href="variants.css">' + CSS)
    s, n = re.subn(r'Lex6 디자인 스킬 <small>[^<]*</small>', '결 · 공 · 동 · 브루 · 심 · 단 <small>같은 화면을 여섯 디자인으로</small>', s)
    if n != 1:
        sys.exit("도구막대 이름을 찾지 못했습니다")
    s = must(s, '<div class="tool-group"><span>테마</span>', STYLE_TABS)
    s = must(s, '<main class="wrap">', '<main class="wrap">' + DIFF)
    s = s.rstrip() + "\n" + SCRIPT
    # preview.html은 게시용 조각(머리 없음)이다. 나란히 보기(iframe)·게시본 부속 파일로도 쓰이므로 표준 모드 머리를 붙인다
    if not s.lstrip().lower().startswith("<!doctype"):
        s = '<!doctype html>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n' + s
    OUT.write_text(s, encoding="utf-8", newline="")
    CMP.write_text(COMPARE, encoding="utf-8", newline="\n")
    print("만들었습니다:", OUT)
    print("만들었습니다:", CMP)


if __name__ == "__main__":
    main()
