# -*- coding: utf-8 -*-
"""Lex6 디자인 스킬 '한 파일 안내서' 만들기 — 비교 시안(variants.html) 전체 + 안내.

lex6-design-guide.html 하나에 표준 전체를 담는다.
- 사람: 열면 디자인(결·공·동·브루·심·단)·테마·크기를 바꿔 보며 토큰·부품·규칙·서명·적용법을 본다.
- AI: 파일 맨 위 주석(규칙 전문)과 <style id="ds-tokens|ds-components|ds-variants">, <script id="ds-js">,
  <script type="text/plain" id="src-...">(문서 원문)만 읽으면 그대로 적용할 수 있다.
페이지 자체가 표준 CSS·JS로 그려지므로 살아 있는 견본이다.

  python -I tools/build-guide.py [복사해 둘 폴더]
결과: 표준 폴더의 lex6-design-guide.html (+ 폴더를 주면 그곳에도 복사)
"""
import html
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "lex6-design-guide.html"


def rd(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def esc(s):
    return html.escape(s, quote=False)


def plain_block(id_, text, lang):
    """실행하지 않는 원문 보관 블록. '</script'만 '<\\/script'로 바꿔 둔다(표시할 때 되돌림)."""
    return '<script type="text/plain" id="%s" data-lang="%s">\n%s\n</script>' % (id_, lang, text.replace("</script", "<\\/script"))


# ---------- 아주 작은 마크다운 변환기(표준 문서에 쓰는 문법만) ----------
def inline(s):
    out = []
    for i, part in enumerate(s.split("`")):
        if i % 2:
            out.append("<code>%s</code>" % esc(part))
        else:
            t = esc(part)
            t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
            t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
            out.append(t)
    return "".join(out)


def md(text, base=2):
    lines, i, out = text.replace("\r\n", "\n").split("\n"), 0, []
    para = []

    def flush():
        if para:
            out.append("<p>%s</p>" % inline(" ".join(para)))
            para.clear()

    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if s.startswith("```"):
            flush()
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith("```"):
                j += 1
            out.append('<pre class="g-pre"><code>%s</code></pre>' % esc("\n".join(lines[i + 1:j])))
            i = j + 1
            continue
        m = re.match(r"^(#{1,4})\s+(.*)", s)
        if m:
            flush()
            lv = min(6, len(m.group(1)) + base - 1)
            out.append("<h%d>%s</h%d>" % (lv, inline(m.group(2)), lv))
            i += 1
            continue
        if s.startswith("|"):
            flush()
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            head, body = rows[0], [r for r in rows[1:] if not all(re.fullmatch(r":?-{2,}:?", c) for c in r)]
            out.append('<div class="table-wrap"><table class="table"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (
                "".join("<th>%s</th>" % inline(c) for c in head),
                "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % inline(c) for c in r) for r in body)))
            continue
        if re.match(r"^(\s*)([-*]|\d+\.)\s+", ln):
            flush()
            ordered = bool(re.match(r"^\s*\d+\.", ln))
            items = []
            while i < len(lines) and (re.match(r"^(\s*)([-*]|\d+\.)\s+", lines[i]) or (lines[i].startswith("   ") and lines[i].strip())):
                cur = lines[i]
                mm = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)", cur)
                if mm and len(mm.group(1)) < 2:
                    items.append([mm.group(3), []])
                elif items:
                    items[-1][1].append(mm.group(3) if mm else cur.strip())
                i += 1
            tag = "ol" if ordered else "ul"
            out.append("<%s>%s</%s>" % (tag, "".join(
                "<li>%s%s</li>" % (inline(t), ("<ul>%s</ul>" % "".join("<li>%s</li>" % inline(x) for x in sub)) if sub else "")
                for t, sub in items), tag))
            continue
        if s.startswith(">"):
            flush()
            out.append('<p class="g-note">%s</p>' % inline(s.lstrip("> ")))
            i += 1
            continue
        if s == "---":
            flush()
            i += 1
            continue
        if not s:
            flush()
        elif not s.startswith("<!--"):
            para.append(s)
        i += 1
    flush()
    return "\n".join(out)


# ---------- 살아 있는 부품 견본 (화면에 그리고, 같은 마크업을 '마크업 보기'로 보여 준다) ----------
DEMOS = [
    ("버튼", "주요(강조) 버튼은 화면당 하나. 나머지는 보조·외곽선·고스트. 크기는 작게 36 · 기본 44 · 크게 52 · 아주 크게 64(히어로·마지막 행동 유도에만).",
     '''<div class="g-row">
  <button class="btn btn-primary">요청 보내기</button>
  <button class="btn btn-secondary">임시 저장</button>
  <button class="btn btn-outline">미리 보기</button>
  <button class="btn btn-ghost">취소</button>
  <button class="btn btn-danger">삭제</button>
</div>
<div class="g-row">
  <button class="btn btn-secondary btn-sm">작게</button>
  <button class="btn btn-secondary">기본</button>
  <button class="btn btn-secondary btn-lg">크게</button>
  <button class="btn btn-primary btn-xl">아주 크게</button>
</div>'''),
    ("입력칸", "라벨은 칸 위, 도움말은 칸 아래. 필수는 label에 .req. 휴대폰 입력 글자는 16px 이상.",
     '''<div class="g-grid2">
  <div class="field"><label class="label req" for="g-title">문서 제목</label><input class="input" id="g-title" placeholder="예: 2027년 민원 안내 개선 계획"><span class="hint">40자 이내로 적습니다.</span></div>
  <div class="field"><label class="label" for="g-dept">담당 부서</label><select class="select" id="g-dept"><option>디지털정책과</option><option>민원제도과</option></select></div>
  <div class="field g-span2"><label class="label" for="g-memo">요청 내용</label><textarea class="textarea" id="g-memo" placeholder="고칠 부분을 구체적으로 적어 주세요"></textarea></div>
</div>'''),
    ("체크·라디오·스위치", "켜고 끄면 바로 반영되는 설정은 스위치, 제출할 때 반영되는 선택은 체크·라디오.",
     '''<div class="g-grid2">
  <div class="choice-list">
    <label class="check"><input type="checkbox" checked><span>붙임 문서를 함께 보냅니다</span></label>
    <label class="radio"><input type="radio" name="g-r" checked><span>내부 결재</span></label>
    <label class="radio"><input type="radio" name="g-r"><span>외부 발송</span></label>
  </div>
  <div class="switch-list">
    <label class="switch"><span>메일 알림<small>결재 요청과 반려를 메일로 받습니다</small></span><input type="checkbox" checked></label>
    <label class="switch"><span>주간 보고서 자동 발송<small>매주 월요일 오전 9시</small></span><input type="checkbox"></label>
  </div>
</div>'''),
    ("칩 · 세그먼트 · 탭", "칩은 거르기, 세그먼트는 같은 내용의 보기 바꾸기, 탭은 다른 내용 사이 이동. 고른 칸 표시는 components.js가 미끄러지듯 옮긴다.",
     '''<div class="chips" data-single>
  <button class="chip" aria-pressed="true">전체 <span class="count">24</span></button>
  <button class="chip" aria-pressed="false">진행 중 <span class="count">3</span></button>
  <button class="chip" aria-pressed="false">조치 필요 <span class="count">5</span></button>
</div>
<div class="segmented" role="tablist"><button role="tab" aria-selected="true">결과</button><button role="tab" aria-selected="false">이력</button><button role="tab" aria-selected="false">설정</button></div>
<div class="tabs" role="tablist"><button role="tab" aria-selected="true">개요</button><button role="tab" aria-selected="false">발견 항목</button><button role="tab" aria-selected="false">조치 기록</button></div>'''),
    ("배지 · 알림 · 토스트", "의미색(통과·검토·위험)은 상태에만. 강조색과 별개다. 토스트는 ds.toast()로 띄운다.",
     '''<div class="g-row">
  <span class="badge badge--accent">신규</span>
  <span class="badge badge--success"><i class="dot"></i>통과</span>
  <span class="badge badge--warning"><i class="dot"></i>검토 필요</span>
  <span class="badge badge--danger"><i class="dot"></i>조치 필요</span>
</div>
<div class="alert alert--info"><svg class="icon"><use href="#i-info"/></svg><div class="grow"><b>12월 1일부터 새 기안 양식을 씁니다</b>이전 양식으로 만든 초안은 11월 30일까지 올려 주세요.</div></div>
<div class="alert alert--warning"><svg class="icon"><use href="#i-info"/></svg><div class="grow"><b>검토가 필요한 항목이 3건 있습니다</b>개인정보가 들어 있을 수 있는 칸을 확인해 주세요.</div></div>
<div class="g-row"><button class="btn btn-secondary" onclick="ds.toast('조치 요청을 보냈습니다')">토스트 띄우기</button></div>'''),
    ("카드 · 표", "구조는 1px 괘선(inset 링)으로 보인다. 표는 .table-wrap 안에서 가로로 스크롤하고, 숫자·날짜 칸은 .num으로 줄바꿈하지 않는다.",
     '''<div class="card">
  <h3 class="h4">이번 주 점검 현황</h3>
  <p class="meta">2026. 12. 5.(토) 기준</p>
  <div class="table-wrap"><table class="table">
    <thead><tr><th>저장소</th><th>담당</th><th>상태</th><th class="num">발견</th><th class="num">점검일</th></tr></thead>
    <tbody>
      <tr><td>민원 안내 챗봇</td><td>디지털정책과</td><td><span class="badge badge--success"><i class="dot"></i>통과</span></td><td class="num">0</td><td class="num">2026. 12. 4.</td></tr>
      <tr><td>예산 집계 도구</td><td>예산담당관</td><td><span class="badge badge--warning"><i class="dot"></i>검토 필요</span></td><td class="num">3</td><td class="num">2026. 12. 3.</td></tr>
      <tr><td>회의실 예약</td><td>총무과</td><td><span class="badge badge--danger"><i class="dot"></i>조치 필요</span></td><td class="num">1,204</td><td class="num">2026. 12. 1.</td></tr>
    </tbody>
  </table></div>
</div>'''),
    ("선택 상자 · 날짜 · 대화상자", "data-ds 속성만 달면 components.js가 동작을 붙인다(검색·키보드·바깥 클릭 닫기·공휴일 달력·포커스 가두기).",
     '''<div class="g-grid2">
  <div class="field"><span class="label" id="g-l-team">담당 팀</span>
    <div class="ds-pop" data-ds="select">
      <button type="button" class="select-trigger" data-ds-trigger aria-haspopup="listbox" aria-expanded="false" aria-labelledby="g-l-team"><span class="value placeholder">팀을 고르세요</span><svg class="icon icon-sm caret"><use href="#i-chev-d"/></svg></button>
      <div class="popover" hidden>
        <ul class="listbox" role="listbox" aria-labelledby="g-l-team">
          <li role="option" class="option" aria-selected="false">스마트행정팀<span class="sub">12명</span></li>
          <li role="option" class="option" aria-selected="false">정보보안팀<span class="sub">8명</span></li>
          <li role="option" class="option" aria-selected="false">데이터정책팀<span class="sub">10명</span></li>
        </ul>
      </div>
      <input type="hidden" name="team">
    </div>
  </div>
  <div class="field"><span class="label" id="g-l-date">회의 날짜</span>
    <div class="ds-pop" data-ds="datepicker" data-mode="single" data-value="2026-12-08">
      <button type="button" class="select-trigger" data-ds-trigger aria-haspopup="dialog" aria-expanded="false" aria-labelledby="g-l-date"><span class="value placeholder">날짜를 고르세요</span><svg class="icon icon-sm trail"><use href="#i-calendar"/></svg></button>
      <div class="popover" hidden role="dialog" aria-label="날짜 고르기"><div class="cal-mount"></div></div>
      <input type="hidden" name="meet-date">
    </div>
  </div>
</div>
<div class="g-row"><button type="button" class="btn btn-outline" data-ds-open="g-dlg">대화상자 열기</button></div>
<dialog class="dialog" id="g-dlg" aria-labelledby="g-dlg-t">
  <h2 id="g-dlg-t">초안을 삭제할까요?</h2>
  <p>지운 초안은 30일 동안 휴지통에서 되살릴 수 있습니다.</p>
  <div class="dialog-actions"><button type="button" class="btn btn-ghost" data-ds-close>취소</button><button type="button" class="btn btn-danger" data-ds-close="delete" data-ds-toast="초안을 휴지통으로 옮겼습니다">삭제</button></div>
</dialog>'''),
    ("진행 · 수치 · 빈 화면", "빈 화면은 이유(첫 사용·검색 결과 없음·오류 등)에 맞는 문구와 행동 하나를 둔다.",
     '''<div class="progress"><i style="width:64%"></i></div>
<div class="stats">
  <div class="stat-cell"><div class="stat-value">128,440</div><div class="stat-label">누적 점검 건수</div></div>
  <div class="stat-cell"><div class="stat-value">99.95%</div><div class="stat-label">올해 가동률</div></div>
  <div class="stat-cell"><div class="stat-value">32</div><div class="stat-label">이용 기관</div></div>
</div>
<div class="empty empty--compact"><span class="icon-box"><svg class="icon"><use href="#i-search"/></svg></span><b>검색 결과가 없습니다</b><p>다른 낱말로 찾거나 거르기를 풀어 보세요.</p><button class="btn btn-secondary btn-sm">거르기 모두 풀기</button></div>'''),
]

SWATCHES = ["--bg", "--bg-subtle", "--surface", "--surface-muted", "--text-1", "--text-2", "--text-3",
            "--accent", "--accent-strong", "--accent-soft", "--text-accent", "--line", "--line-strong",
            "--success", "--warning", "--danger"]

SOURCES = [  # (id, 파일, 언어, 설명)
    ("src-core-rules", "integrations/core-rules.md", "md", "AI 도구용 규칙 정본(어떤 AI에든 그대로 붙여 넣는 글)"),
    ("src-skill", "SKILL.md", "md", "규칙 전체(토큰 표·부품 규칙·문구·금지·체크리스트·변경 이력)"),
    ("src-controls", "references/controls.md", "md", "폼·도구(선택 상자·날짜·메뉴·대화상자·표 도구) 고르는 기준과 마크업"),
    ("src-web", "references/web.md", "md", "웹 랜딩·업무앱 레이아웃"),
    ("src-app", "references/app.md", "md", "모바일 앱 레이아웃"),
    ("src-adapters", "references/adapters.md", "md", "Tailwind·React·FastAPI·Streamlit·React Native 연결법"),
    ("src-tailwind", "tailwind-preset.js", "js", "Tailwind v3 프리셋"),
    ("src-tokens-ts", "tokens.ts", "ts", "React Native·Expo용 토큰"),
]


def must(s, old, new, count=1):
    n = s.count(old)
    if n != count:
        sys.exit("variants.html 구조가 바뀌어 찾지 못했습니다(%d곳): %s" % (n, old[:70]))
    return s.replace(old, new)


def part(tpl, name):
    a = tpl.index("<!--PART:%s-->" % name) + len("<!--PART:%s-->" % name)
    b = tpl.find("<!--PART:", a)
    return tpl[a:b if b >= 0 else None].strip("\n") + "\n"


def main():
    ver = re.search(r"^# Lex6 디자인 스킬 v([\d.]+)", rd("SKILL.md"), re.M).group(1)
    core = rd("integrations/core-rules.md")
    seal = rd("assets/brand/lex6-seal.svg").strip()
    seal_solid = rd("assets/brand/lex6-seal-solid.svg").strip()
    seal_mono = rd("assets/brand/lex6-seal-mono.svg").strip().replace("lex6-seal-cut", "lex6-seal-cut-mono")
    wordmark = rd("assets/brand/lex6-wordmark.svg").strip()
    tpl = (ROOT / "tools" / "guide-template.html").read_text(encoding="utf-8")

    demos = []
    for n, (title, desc, code) in enumerate(DEMOS, 1):
        demos.append('<section class="g-demo" id="demo-%d"><h3>%s</h3><p class="meta">%s</p><div class="g-live">%s</div>'
                     '<details class="g-code"><summary>마크업 보기</summary><button type="button" class="btn btn-ghost btn-sm g-copy" data-copy-text>복사</button>'
                     '<pre class="g-pre"><code>%s</code></pre></details></section>' % (n, esc(title), inline(desc), code, esc(code)))
    sources = [plain_block(id_, rd(rel), lang) for id_, rel, lang, _d in SOURCES]
    src_list = "".join(
        '<details class="g-src"><summary><code>%s</code><span>%s</span></summary><div class="g-src-bar"><button type="button" class="btn btn-secondary btn-sm" data-copy-src="%s">전체 복사</button>'
        '<button type="button" class="btn btn-ghost btn-sm" data-save-src="%s" data-name="%s">파일로 저장</button></div><pre class="g-pre" data-fill="%s"></pre></details>'
        % (f, d, i, i, pathlib.PurePosixPath(f).name, i)
        for i, f, d in [("ds-tokens", "tokens.css", "정본 값: 색·글꼴·간격·모서리·움직임·크기 단계·서명"),
                        ("ds-components", "components.css", "부품 모양"),
                        ("ds-variants", "variants.css", "공·동·브루·심·단 값(시안)"),
                        ("ds-js", "components.js", "동작(의존성 없음)")]
        + [(i, f, d) for i, f, _l, d in SOURCES])

    def fill(t):
        return (t.replace("{{VER}}", ver)
                 .replace("{{AI_RULES}}", core.replace("-->", "- ->"))
                 .replace("{{RULES_HTML}}", md(core.split("\n", 1)[1], base=2))
                 .replace("{{APPLY_HTML}}", md(rd("docs/apply-guide.md").split("\n", 1)[1], base=2))
                 .replace("{{DEMOS}}", "\n".join(demos))
                 .replace("{{SEAL}}", seal).replace("{{SEAL_SOLID}}", seal_solid).replace("{{SEAL_MONO}}", seal_mono)
                 .replace("{{WORDMARK}}", wordmark)
                 .replace("{{SOURCE_LIST}}", src_list))

    # 바탕: 게시본과 같은 비교 시안(다섯 화면 × 여섯 디자인)
    s = rd("variants.html")
    s = must(s, "<!doctype html>\n", "<!doctype html>\n" + fill(part(tpl, "COMMENT")))
    s = must(s, "<title>결 변주 시안</title>", "<title>Lex6 디자인 스킬 안내서</title>")
    # 외부 파일을 안에 넣는다(한 파일로 어디서든 열리게)
    s = must(s, '<link rel="stylesheet" href="tokens.css">', '<style id="ds-tokens">\n' + rd("tokens.css") + "</style>")
    s = must(s, '<link rel="stylesheet" href="components.css">', '<style id="ds-components">\n' + rd("components.css") + "</style>")
    s = must(s, '<link rel="stylesheet" href="variants.css">', '<style id="ds-variants">\n' + rd("variants.css") + "</style>\n" + part(tpl, "CSS"))
    s = must(s, '<script src="components.js"></script>', '<script id="ds-js">\n' + rd("components.js") + "</script>")
    # 화면 탭: 맨 앞 '안내', 맨 뒤 '여섯 디자인 나란히'. 주소에 화면이 없으면 '안내'부터
    s = must(s, '<button role="tab" data-view="tokens">토큰·컴포넌트</button>',
             '<button role="tab" data-view="guide">안내</button>\n        <button role="tab" data-view="tokens">토큰·컴포넌트</button>')
    s = must(s, '<button role="tab" data-view="app">모바일 앱</button>',
             '<button role="tab" data-view="app">모바일 앱</button>\n        <button role="tab" data-view="compare">여섯 디자인 나란히</button>')
    s = must(s, 'var views = ["tokens", "controls", "web", "webapp", "app"];', 'var views = ["guide", "tokens", "controls", "web", "webapp", "app", "compare"];')
    s = must(s, 'if (views.indexOf(v) < 0) v = "tokens";', 'if (views.indexOf(v) < 0) v = "guide";')
    s = must(s, 'href="compare.html">여섯 디자인 나란히 보기</a>', 'href="#compare">여섯 디자인 나란히 보기</a>')
    s = must(s, '<section class="view" id="view-tokens" hidden>', fill(part(tpl, "SECTIONS")) + '<section class="view" id="view-tokens" hidden>')
    s = s.rstrip() + "\n" + "\n".join(sources) + "\n" + part(tpl, "SCRIPT")
    left = re.findall(r"\{\{[A-Z_]+\}\}", s)
    if left:
        sys.exit("채우지 못한 자리: %s" % left)
    OUT.write_text(s, encoding="utf-8", newline="\n")
    print("만들었습니다:", OUT, "(%.0f KB)" % (OUT.stat().st_size / 1024))
    if len(sys.argv) > 1:
        dst = pathlib.Path(sys.argv[1]) / OUT.name
        shutil.copyfile(OUT, dst)
        print("복사했습니다:", dst)


if __name__ == "__main__":
    main()
