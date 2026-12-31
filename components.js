/* ==========================================================================
   Lex6 디자인 스킬(결) 동작 v1.8 (2026-12-04)
   의존성 없음. components.css와 함께 쓴다. HTML에 data-ds 속성만 달면 붙는다.
   React/Vue 프로젝트는 이 파일 대신 같은 마크업·클래스를 컴포넌트로 옮기거나
   Radix·Headless UI 같은 접근성 라이브러리에 components.css 클래스를 입힌다.

   data-ds="select"       선택 상자(검색·그룹 가능)        → ds:change
   data-ds="multiselect"  다중 선택(태그)                  → ds:change
   data-ds="datepicker"   날짜 하나 / data-mode="range" 기간 → ds:change
   data-ds="calendar"     펼친 달력
   data-ds="menu"         더 보기 메뉴                      → ds:select
   data-ds="dropzone"     파일 올리기                       → ds:files
   data-ds="table"        표 선택·정렬 (+ data-ds-bulk-for 일괄 바)
   data-ds="amount"       금액 천 단위 쉼표 + 한글 단위 도움말
   data-ds="check-group"  전체 선택 체크박스(data-check-all)
   data-ds-open="id"      대화상자·서랍 열기 / data-ds-close 닫기
   data-ds-toast="문구"   토스트 (data-tone="success|danger")
   Ctrl/⌘+K               dialog#palette 가 있으면 명령 찾기 열기
   --- 움직임 (v1.4) — 움직임 줄이기 설정이면 모두 건너뛰고 최종 상태를 그대로 둔다 ---
   data-ds-countup        숫자 올라가기(글자 속 첫 숫자를 0부터, 보일 때 한 번)
   data-ds="ring"         진행 링(style="--p:86")을 보일 때 0부터 채움
   data-ds="stagger"      자식들이 40ms 간격으로 떠오름(보일 때 한 번)
   data-ds-step="next|prev|번호" data-ds-target="id"  번호 단계(.progress-steps/.wizard) 옮기기 → ds:step
   data-ds-remove="문구"  가장 가까운 [data-ds-item]·li·tr를 접어 지우고 '되돌리기' 토스트 → ds:remove / ds:restore / ds:commit
   data-ds="sticky"       붙으면 .is-stuck(아래 그림자)
   data-ds-replay="id"    그 영역의 움직임 다시 보기
   .segmented / .tabs (role=tablist)  고른 칸 표시가 미끄러져 옮겨 감(자동)
   ds.transition(fn)      확대 전환(View Transitions). 지원하지 않으면 바로 fn()
   data-ds-size="md|lg|xl" 글자·버튼 크기 단계(공공 누리집 '글자 크기'). html[data-size]를 바꾸고 기억한다 → ds:size
   ========================================================================== */
(function () {
  "use strict";
  const doc = document;
  const $ = (s, r) => (r || doc).querySelector(s);
  const $$ = (s, r) => Array.from((r || doc).querySelectorAll(s));
  const emit = (el, name, detail) => el.dispatchEvent(new CustomEvent(name, { bubbles: true, detail }));

  /* ---------- 날짜 도구 ---------- */
  const DOW = ["일", "월", "화", "수", "목", "금", "토"];
  // 2026년 공휴일(예시 데이터). 실제 서비스는 공공데이터포털 '한국천문연구원 특일 정보' API로 받아 바꿔 넣는다.
  const HOLIDAYS = {
    "2026-01-01": "신정", "2026-02-16": "설날 연휴", "2026-02-17": "설날", "2026-02-18": "설날 연휴",
    "2026-03-01": "삼일절", "2026-03-02": "대체공휴일", "2026-05-05": "어린이날", "2026-05-24": "부처님오신날",
    "2026-05-25": "대체공휴일", "2026-06-03": "지방선거", "2026-06-06": "현충일", "2026-08-15": "광복절",
    "2026-08-17": "대체공휴일", "2026-09-24": "추석 연휴", "2026-09-25": "추석", "2026-09-26": "추석 연휴",
    "2026-10-03": "개천절", "2026-10-05": "대체공휴일", "2026-10-09": "한글날", "2026-12-25": "성탄절",
  };
  const pad = (n) => (n < 10 ? "0" : "") + n;
  const iso = (d) => d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate());
  const parse = (s) => { if (!s) return null; const p = s.split("-"); return new Date(+p[0], +p[1] - 1, +p[2]); };
  const same = (a, b) => !!(a && b && iso(a) === iso(b));
  const today = () => { const t = new Date(); return new Date(t.getFullYear(), t.getMonth(), t.getDate()); };
  const fmt = (d) => d.getFullYear() + ". " + (d.getMonth() + 1) + ". " + d.getDate() + ".(" + DOW[d.getDay()] + ")";
  const fmtShort = (d) => (d.getMonth() + 1) + ". " + d.getDate() + ".(" + DOW[d.getDay()] + ")";
  const fmtRange = (a, b) => {
    if (!a) return "";
    if (!b) return fmt(a) + " ~";
    return fmt(a) + " ~ " + (a.getFullYear() === b.getFullYear() ? fmtShort(b) : fmt(b));
  };

  function Calendar(el, opt) {
    const st = { mode: opt.mode || "single", value: opt.value || null, start: opt.start || null, end: opt.end || null, min: opt.min || null, view: null };
    const base = st.value || st.start || today();
    st.view = new Date(base.getFullYear(), base.getMonth(), 1);
    el.classList.add("calendar");

    function render(focusIso) {
      const y = st.view.getFullYear(), m = st.view.getMonth();
      const gridStart = new Date(y, m, 1 - new Date(y, m, 1).getDay());
      const t = today();
      let h = '<div class="cal-head"><span class="cal-title" aria-live="polite">' + y + "년 " + (m + 1) + '월</span><div class="cal-nav">' +
        '<button type="button" class="btn btn-ghost" data-cal="prev" aria-label="이전 달">‹</button>' +
        '<button type="button" class="btn btn-ghost" data-cal="today">오늘</button>' +
        '<button type="button" class="btn btn-ghost" data-cal="next" aria-label="다음 달">›</button></div></div><div class="cal-grid">';
      DOW.forEach((d, i) => { h += '<span class="cal-dow' + (i === 0 ? " is-sun" : i === 6 ? " is-sat" : "") + '">' + d + "</span>"; });
      for (let i = 0; i < 42; i++) {
        const d = new Date(gridStart.getFullYear(), gridStart.getMonth(), gridStart.getDate() + i);
        const k = iso(d), c = ["cal-day"], hol = HOLIDAYS[k];
        if (d.getMonth() !== m) c.push("is-out");
        if (d.getDay() === 0) c.push("is-sun");
        if (d.getDay() === 6) c.push("is-sat");
        if (hol) c.push("is-holiday");
        if (same(d, t)) c.push("is-today");
        if (st.mode === "single" && same(d, st.value)) c.push("is-selected");
        if (st.mode === "range") {
          if (same(d, st.start)) c.push("range-start");
          if (same(d, st.end)) c.push("range-end");
          if (st.start && st.end && d > st.start && d < st.end) c.push("in-range");
        }
        const dis = st.min && d < st.min;
        const label = (d.getMonth() + 1) + "월 " + d.getDate() + "일 " + DOW[d.getDay()] + "요일" + (hol ? ", " + hol : "") + (same(d, t) ? ", 오늘" : "");
        h += '<button type="button" tabindex="-1" class="' + c.join(" ") + '" data-date="' + k + '" aria-label="' + label + '"' +
          (hol ? ' title="' + hol + '"' : "") + (dis ? " disabled" : "") +
          (c.indexOf("is-selected") > -1 || c.indexOf("range-start") > -1 || c.indexOf("range-end") > -1 ? ' aria-pressed="true"' : "") + ">" + d.getDate() + "</button>";
      }
      el.innerHTML = h + "</div>";
      const target = (focusIso && el.querySelector('[data-date="' + focusIso + '"]')) ||
        el.querySelector(".is-selected:not(.is-out), .range-start:not(.is-out)") ||
        el.querySelector(".is-today:not(.is-out)") || el.querySelector(".cal-day:not(.is-out)");
      if (target) { target.tabIndex = 0; if (focusIso) target.focus(); }
    }

    el.addEventListener("click", (e) => {
      const b = e.target.closest("button");
      if (!b || !el.contains(b)) return;
      const a = b.getAttribute("data-cal");
      if (a === "prev" || a === "next") { st.view = new Date(st.view.getFullYear(), st.view.getMonth() + (a === "next" ? 1 : -1), 1); render(); return; }
      if (a === "today") { const t = today(); st.view = new Date(t.getFullYear(), t.getMonth(), 1); render(iso(t)); return; }
      const k = b.getAttribute("data-date");
      if (!k) return;
      const d = parse(k);
      if (st.mode === "single") st.value = d;
      else if (!st.start || st.end) { st.start = d; st.end = null; }
      else if (d < st.start) { st.end = st.start; st.start = d; }
      else st.end = d;
      if (d.getMonth() !== st.view.getMonth()) st.view = new Date(d.getFullYear(), d.getMonth(), 1);
      render(k);
      if (opt.onChange) opt.onChange(st);
    });
    el.addEventListener("keydown", (e) => {
      const b = e.target.closest(".cal-day");
      const step = { ArrowLeft: -1, ArrowRight: 1, ArrowUp: -7, ArrowDown: 7 }[e.key];
      if (!b || !step) return;
      e.preventDefault();
      const d = parse(b.getAttribute("data-date"));
      d.setDate(d.getDate() + step);
      if (d.getMonth() !== st.view.getMonth() || d.getFullYear() !== st.view.getFullYear()) st.view = new Date(d.getFullYear(), d.getMonth(), 1);
      render(iso(d));
    });
    render();
    return {
      state: st,
      render,
      set(o) {
        Object.assign(st, o);
        const b = st.value || st.start;
        if (b) st.view = new Date(b.getFullYear(), b.getMonth(), 1);
        render();
      },
    };
  }

  /* ---------- 떠 있는 상자(팝오버) 공통 ---------- */
  let openPop = null;
  // 화면 가장자리 8px 안으로 들어오게 가로 위치를 맞춘다(왼쪽·오른쪽 어느 쪽으로도 나가지 않게)
  function placePopover(pop) {
    pop.classList.remove("popover--end");
    pop.style.left = "";
    pop.style.right = "";
    const vw = doc.documentElement.clientWidth, gap = 8;
    pop.style.maxWidth = vw - gap * 2 + "px"; // 100vw는 스크롤바를 포함하므로 실제 보이는 폭으로 제한
    let r = pop.getBoundingClientRect(), dx = 0;
    if (r.right > vw - gap) dx = vw - gap - r.right;
    if (r.left + dx < gap) dx = gap - r.left;
    if (dx) { pop.style.left = pop.offsetLeft + dx + "px"; pop.style.right = "auto"; }
  }
  window.addEventListener("resize", () => { if (openPop) placePopover(popOf(openPop)); });
  const popOf = (w) => w.querySelector(":scope > .popover");
  const trigOf = (w) => w.querySelector(":scope > [data-ds-trigger], :scope > .tag-input");
  function setOpen(w, open) {
    const pop = popOf(w);
    if (!pop) return;
    if (open && openPop && openPop !== w) setOpen(openPop, false);
    pop.hidden = !open;
    const trig = w.querySelector(":scope > [data-ds-trigger]");
    if (trig) trig.setAttribute("aria-expanded", String(open));
    if (open) {
      openPop = w;
      placePopover(pop);
      emit(w, "ds:open");
    } else if (openPop === w) openPop = null;
  }
  doc.addEventListener("pointerdown", (e) => {
    if (openPop && e.composedPath().indexOf(openPop) < 0) setOpen(openPop, false);
  });
  doc.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && openPop) {
      const w = openPop;
      setOpen(w, false);
      const t = trigOf(w);
      if (t) (t.matches("input, button") ? t : $("input, button", t) || t).focus();
      e.preventDefault();
    }
  });

  function listNav(list, getOpts, onEnter) {
    return function (e) {
      const opts = getOpts(), cur = list.querySelector(".is-focused"), i = opts.indexOf(cur);
      if (e.key === "ArrowDown") { e.preventDefault(); focusOpt(list, opts[Math.min(i + 1, opts.length - 1)]); return true; }
      if (e.key === "ArrowUp") { e.preventDefault(); focusOpt(list, opts[Math.max(i - 1, 0)]); return true; }
      if (e.key === "Enter" && cur) { e.preventDefault(); onEnter(cur); return true; }
      return false;
    };
  }
  function focusOpt(list, o) {
    $$(".is-focused", list).forEach((x) => x.classList.remove("is-focused"));
    if (o) { o.classList.add("is-focused"); o.scrollIntoView({ block: "nearest" }); }
  }
  const labelOf = (o) => o.getAttribute("data-label") || (o.childNodes[0] && o.childNodes[0].textContent.trim()) || o.textContent.trim();
  function filterList(list, q) {
    q = q.trim().toLowerCase();
    let shown = 0;
    $$('[role="option"]', list).forEach((o) => { o.hidden = !!q && o.textContent.toLowerCase().indexOf(q) < 0; if (!o.hidden) shown++; });
    $$(".list-group-label", list).forEach((g) => { g.hidden = !!q; });
    let empty = $(".list-empty", list);
    if (!shown) {
      if (!empty) { empty = doc.createElement("li"); empty.className = "list-empty"; empty.setAttribute("role", "presentation"); empty.textContent = "찾는 항목이 없습니다"; list.appendChild(empty); }
    } else if (empty) empty.remove();
  }

  /* ---------- 선택 상자 ---------- */
  function initSelect(w) {
    const trig = $("[data-ds-trigger]", w), list = $('[role="listbox"]', w), val = $(".value", trig);
    const hidden = $(':scope > input[type="hidden"]', w), search = $(".popover-search input", w);
    const opts = () => $$('[role="option"]', list).filter((o) => !o.hidden && o.getAttribute("aria-disabled") !== "true");
    function choose(o) {
      $$('[role="option"]', list).forEach((x) => x.setAttribute("aria-selected", String(x === o)));
      val.textContent = (w.getAttribute("data-prefix") || "") + labelOf(o);
      val.classList.remove("placeholder");
      if (hidden) hidden.value = o.getAttribute("data-value") || labelOf(o);
      setOpen(w, false);
      trig.focus();
      emit(w, "ds:change", { value: hidden ? hidden.value : labelOf(o), label: labelOf(o) });
    }
    const pre = $('[role="option"][aria-selected="true"]', list);
    if (pre) { val.textContent = (w.getAttribute("data-prefix") || "") + labelOf(pre); val.classList.remove("placeholder"); if (hidden) hidden.value = pre.getAttribute("data-value") || labelOf(pre); }
    list.addEventListener("click", (e) => { const o = e.target.closest('[role="option"]'); if (o && o.getAttribute("aria-disabled") !== "true") choose(o); });
    list.addEventListener("mousemove", (e) => { const o = e.target.closest('[role="option"]'); if (o) focusOpt(list, o); });
    w.addEventListener("ds:open", () => {
      if (search) { search.value = ""; filterList(list, ""); setTimeout(() => search.focus()); }
      focusOpt(list, $('[aria-selected="true"]', list) || opts()[0]);
    });
    if (search) search.addEventListener("input", () => { filterList(list, search.value); focusOpt(list, opts()[0]); });
    const nav = listNav(list, opts, choose);
    w.addEventListener("keydown", (e) => {
      const open = !popOf(w).hidden;
      if (!open && (e.key === "ArrowDown" || e.key === "ArrowUp") && e.target === trig) { e.preventDefault(); setOpen(w, true); return; }
      if (open) nav(e);
    });
  }

  /* ---------- 다중 선택 ---------- */
  function initMulti(w) {
    const box = $(".tag-input", w), input = $("input", box), list = $('[role="listbox"]', w);
    const ph = input.getAttribute("placeholder") || "";
    const opts = () => $$('[role="option"]', list).filter((o) => !o.hidden);
    function sync() {
      $$(".tag", box).forEach((t) => t.remove());
      $$('[role="option"][aria-selected="true"]', list).forEach((o) => {
        const t = doc.createElement("span"), label = labelOf(o);
        t.className = "tag";
        t.innerHTML = '<span></span><button type="button">×</button>';
        t.firstChild.textContent = label;
        t.lastChild.setAttribute("aria-label", label + " 빼기");
        t.lastChild.addEventListener("click", (ev) => { ev.stopPropagation(); o.setAttribute("aria-selected", "false"); sync(); input.focus(); });
        box.insertBefore(t, input);
      });
      input.placeholder = $(".tag", box) ? "" : ph;
      emit(w, "ds:change", { values: $$('[role="option"][aria-selected="true"]', list).map(labelOf) });
    }
    function toggle(o) {
      o.setAttribute("aria-selected", String(o.getAttribute("aria-selected") !== "true"));
      input.value = ""; filterList(list, ""); sync(); input.focus();
    }
    input.addEventListener("focus", () => { if (popOf(w).hidden) setOpen(w, true); });
    box.addEventListener("click", (e) => { if (e.target === box) input.focus(); });
    input.addEventListener("input", () => { setOpen(w, true); filterList(list, input.value); focusOpt(list, opts()[0]); });
    list.addEventListener("click", (e) => { const o = e.target.closest('[role="option"]'); if (o) toggle(o); });
    const nav = listNav(list, opts, toggle);
    input.addEventListener("keydown", (e) => {
      if (popOf(w).hidden && e.key === "ArrowDown") { setOpen(w, true); return; }
      if (nav(e)) return;
      if (e.key === "Backspace" && !input.value) {
        const sel = $$('[role="option"][aria-selected="true"]', list).pop();
        if (sel) { sel.setAttribute("aria-selected", "false"); sync(); }
      }
    });
    sync();
  }

  /* ---------- 날짜 고르기 ---------- */
  function initDatepicker(w) {
    const trig = $("[data-ds-trigger]", w), val = $(".value", trig), mode = w.getAttribute("data-mode") || "single";
    const mount = $(".cal-mount", w), hidden = $$(':scope > input[type="hidden"]', w), ph = val.textContent;
    function show(st) {
      const txt = mode === "single" ? (st.value ? fmt(st.value) : "") : fmtRange(st.start, st.end);
      val.textContent = txt ? (w.getAttribute("data-prefix") || "") + txt : ph;
      val.classList.toggle("placeholder", !txt);
      if (hidden[0]) hidden[0].value = mode === "single" ? (st.value ? iso(st.value) : "") : (st.start ? iso(st.start) : "");
      if (hidden[1]) hidden[1].value = st.end ? iso(st.end) : "";
    }
    const cal = Calendar(mount, {
      mode,
      value: parse(w.getAttribute("data-value")),
      start: parse(w.getAttribute("data-start")),
      end: parse(w.getAttribute("data-end")),
      min: parse(w.getAttribute("data-min")),
      onChange(st) {
        show(st);
        $$("[data-preset]", w).forEach((x) => x.setAttribute("aria-pressed", "false"));
        if (mode === "single") { setOpen(w, false); trig.focus(); }
        emit(w, "ds:change", { value: st.value, start: st.start, end: st.end });
      },
    });
    show(cal.state);
    $$("[data-preset]", w).forEach((b) => b.addEventListener("click", () => {
      const t = today(), p = b.getAttribute("data-preset");
      let s = new Date(t), e = new Date(t);
      if (p === "week") { s.setDate(t.getDate() - t.getDay()); e = new Date(s); e.setDate(s.getDate() + 6); }
      else if (p === "month") { s = new Date(t.getFullYear(), t.getMonth(), 1); e = new Date(t.getFullYear(), t.getMonth() + 1, 0); }
      else if (p === "lastmonth") { s = new Date(t.getFullYear(), t.getMonth() - 1, 1); e = new Date(t.getFullYear(), t.getMonth(), 0); }
      else if (p === "last30") { s.setDate(t.getDate() - 29); }
      else if (p === "quarter") { const q = Math.floor(t.getMonth() / 3) * 3; s = new Date(t.getFullYear(), q, 1); e = new Date(t.getFullYear(), q + 3, 0); }
      cal.set({ start: s, end: e });
      show(cal.state);
      $$("[data-preset]", w).forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
    }));
    $$("[data-cal-action]", w).forEach((b) => b.addEventListener("click", () => {
      if (b.getAttribute("data-cal-action") === "clear") { cal.set({ value: null, start: null, end: null }); show(cal.state); return; }
      setOpen(w, false); trig.focus();
      emit(w, "ds:change", { value: cal.state.value, start: cal.state.start, end: cal.state.end });
    }));
    w.addEventListener("ds:open", () => { const f = $('.cal-day[tabindex="0"]', mount); if (f) setTimeout(() => f.focus()); });
  }

  /* ---------- 메뉴 ---------- */
  function initMenu(w) {
    const pop = popOf(w);
    w.addEventListener("ds:open", () => { const f = $(".menu-item", pop); if (f) setTimeout(() => f.focus()); });
    pop.addEventListener("click", (e) => {
      const it = e.target.closest(".menu-item");
      if (!it) return;
      setOpen(w, false);
      emit(w, "ds:select", { item: it, label: it.textContent.trim() });
    });
    pop.addEventListener("keydown", (e) => {
      const items = $$(".menu-item", pop), i = items.indexOf(doc.activeElement);
      if (e.key === "ArrowDown") { e.preventDefault(); (items[i + 1] || items[0]).focus(); }
      if (e.key === "ArrowUp") { e.preventDefault(); (items[i - 1] || items[items.length - 1]).focus(); }
    });
  }

  /* ---------- 파일 올리기 ---------- */
  function initDropzone(z) {
    const input = $('input[type="file"]', z);
    const send = (files) => emit(z, "ds:files", { files: Array.from(files) });
    z.addEventListener("click", (e) => { if (e.target !== input) input.click(); });
    z.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); input.click(); } });
    ["dragenter", "dragover"].forEach((t) => z.addEventListener(t, (e) => { e.preventDefault(); z.classList.add("is-over"); }));
    ["dragleave", "dragend", "drop"].forEach((t) => z.addEventListener(t, () => z.classList.remove("is-over")));
    z.addEventListener("drop", (e) => { e.preventDefault(); if (e.dataTransfer) send(e.dataTransfer.files); });
    input.addEventListener("change", () => { send(input.files); input.value = ""; });
  }

  /* ---------- 표: 선택·정렬 ---------- */
  function initTable(t) {
    const all = $("thead .check-cell input", t);
    const rows = () => $$("tbody tr", t);
    const boxOf = (r) => $(".check-cell input", r);
    function update() {
      const boxes = rows().map(boxOf).filter(Boolean), n = boxes.filter((b) => b.checked).length;
      if (all) { all.checked = n > 0 && n === boxes.length; all.indeterminate = n > 0 && n < boxes.length; }
      rows().forEach((r) => { const b = boxOf(r); r.classList.toggle("is-selected", !!(b && b.checked)); });
      const bar = t.id && $('[data-ds-bulk-for="' + t.id + '"]');
      if (bar) { bar.hidden = n === 0; const c = $("[data-ds-count]", bar); if (c) c.textContent = n; }
    }
    t.addEventListener("change", (e) => {
      if (e.target === all) rows().forEach((r) => { const b = boxOf(r); if (b) b.checked = all.checked; });
      update();
    });
    t.addEventListener("ds:clear", () => { rows().forEach((r) => { const b = boxOf(r); if (b) b.checked = false; }); update(); });
    $$("th[aria-sort] button", t).forEach((btn) => btn.addEventListener("click", () => {
      const th = btn.closest("th"), idx = Array.from(th.parentNode.children).indexOf(th);
      const dir = th.getAttribute("aria-sort") === "ascending" ? "descending" : "ascending";
      $$("th[aria-sort]", t).forEach((x) => x.setAttribute("aria-sort", "none"));
      th.setAttribute("aria-sort", dir);
      const key = (r) => { const c = r.children[idx]; return (c.getAttribute("data-sort") || c.textContent).trim(); };
      const rs = rows().sort((a, b) => {
        const x = key(a), y = key(b), nx = parseFloat(x.replace(/[^0-9.-]/g, "")), ny = parseFloat(y.replace(/[^0-9.-]/g, ""));
        const r = /^[\d,.\-\s원%]+$/.test(x) && !isNaN(nx) && !isNaN(ny) ? nx - ny : x.localeCompare(y, "ko");
        return dir === "ascending" ? r : -r;
      });
      rs.forEach((r) => t.tBodies[0].appendChild(r));
    }));
    update();
  }

  /* ---------- 금액 ---------- */
  function korUnit(n) {
    if (!n) return "";
    const eok = Math.floor(n / 1e8), man = Math.floor((n % 1e8) / 1e4), rest = n % 1e4;
    const parts = [];
    if (eok) parts.push(eok.toLocaleString("ko-KR") + "억");
    if (man) parts.push(man.toLocaleString("ko-KR") + "만");
    if (rest && !eok) parts.push(rest.toLocaleString("ko-KR"));
    return parts.join(" ") + " 원";
  }
  function initAmount(inp) {
    const hint = inp.id && $('[data-amount-hint="' + inp.id + '"]');
    const run = () => {
      const n = parseInt(inp.value.replace(/[^\d]/g, ""), 10);
      inp.value = isNaN(n) ? "" : n.toLocaleString("ko-KR");
      if (hint) hint.textContent = isNaN(n) ? "숫자만 넣어 주세요." : korUnit(n);
    };
    inp.addEventListener("input", run);
    run();
  }

  /* ---------- 전체 선택 체크박스 ---------- */
  function initCheckGroup(g) {
    const all = $("[data-check-all]", g);
    const items = () => $$('input[type="checkbox"]:not([data-check-all])', g);
    const update = () => { const n = items().filter((b) => b.checked).length; all.checked = n === items().length; all.indeterminate = n > 0 && n < items().length; };
    g.addEventListener("change", (e) => { if (e.target === all) items().forEach((b) => { b.checked = all.checked; }); update(); });
    update();
  }

  /* ---------- 명령 찾기 (Ctrl/⌘+K) ---------- */
  function initPalette(d) {
    const input = $(".palette-input input", d), list = $('[role="listbox"]', d);
    const opts = () => $$('[role="option"]', list).filter((o) => !o.hidden);
    const go = (o) => { d.close(); emit(d, "ds:select", { item: o, label: labelOf(o) }); };
    d.addEventListener("close", () => { input.value = ""; filterList(list, ""); });
    input.addEventListener("input", () => { filterList(list, input.value); focusOpt(list, opts()[0]); });
    input.addEventListener("keydown", listNav(list, opts, go));
    list.addEventListener("click", (e) => { const o = e.target.closest('[role="option"]'); if (o) go(o); });
    list.addEventListener("mousemove", (e) => { const o = e.target.closest('[role="option"]'); if (o) focusOpt(list, o); });
    d.addEventListener("ds:shown", () => { focusOpt(list, opts()[0]); input.focus(); });
  }
  doc.addEventListener("keydown", (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
      const p = $("dialog.palette");
      if (p && !p.open) { e.preventDefault(); p.showModal(); emit(p, "ds:shown"); }
    }
  });

  /* ---------- 토스트 ---------- */
  function toast(msg, tone, action, ms) {
    let s = $(".toast-stack");
    if (!s) { s = doc.createElement("div"); s.className = "toast-stack"; s.setAttribute("role", "status"); s.setAttribute("aria-live", "polite"); doc.body.appendChild(s); }
    const t = doc.createElement("div");
    t.className = "toast";
    const dot = doc.createElement("i");
    dot.className = "dot";
    dot.style.color = tone === "danger" ? "var(--danger)" : tone === "success" ? "var(--success)" : "var(--text-inverse-2)";
    t.appendChild(dot);
    t.appendChild(doc.createTextNode(msg));
    const leave = () => { if (t.__left) return; t.__left = true; t.classList.add("is-leaving"); setTimeout(() => t.remove(), 320); };
    if (action) {
      const b = doc.createElement("button");
      b.type = "button"; b.className = "toast-action"; b.textContent = action.label;
      b.addEventListener("click", () => { if (action.onClick) action.onClick(); leave(); });
      t.appendChild(b);
    }
    s.appendChild(t);
    setTimeout(leave, ms || (action ? 5000 : 2600)); // 되돌리기가 있으면 누를 시간을 더 준다
    return t;
  }

  /* ---------- 움직임 공통 ---------- */
  const reduced = () => !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
  const within = (root, sel) => (root.matches && root.matches(sel) ? [root] : []).concat($$(sel, root));
  // 화면에 들어올 때 한 번 실행. 숨은 화면(hidden) 안에 있으면 보이게 될 때 실행된다
  const io = "IntersectionObserver" in window ? new IntersectionObserver((ents) => {
    ents.forEach((en) => {
      if (!en.isIntersecting) return;
      io.unobserve(en.target);
      const f = en.target.__dsOnVisible; en.target.__dsOnVisible = null;
      if (f) f();
    });
  }, { rootMargin: "0px 0px -8% 0px" }) : null;
  function whenVisible(el, fn) { if (!io) { fn(); return; } el.__dsOnVisible = fn; io.observe(el); }

  /* 숫자 올라가기: "24건" "3.2일" "128,440" "99.95%"처럼 글자 속 첫 숫자만 0부터 올린다 */
  const NUM = /-?\d[\d,]*(?:\.\d+)?/;
  function countParts(el) {
    if (el.__dsFinal == null) el.__dsFinal = el.textContent;
    const txt = el.__dsFinal, m = txt.match(NUM);
    if (!m) return null;
    const raw = m[0];
    return { txt, pre: txt.slice(0, m.index), post: txt.slice(m.index + raw.length), target: parseFloat(raw.replace(/,/g, "")), dec: (raw.split(".")[1] || "").length, comma: raw.indexOf(",") > -1 };
  }
  const numText = (c, v) => c.pre + (c.comma ? v.toLocaleString("ko-KR", { minimumFractionDigits: c.dec, maximumFractionDigits: c.dec }) : v.toFixed(c.dec)) + c.post;
  function armCount(el) { const c = countParts(el); if (c) el.textContent = numText(c, 0); }
  function playCount(el) {
    const c = countParts(el);
    if (!c) return;
    if (reduced()) { el.textContent = c.txt; return; }
    cancelAnimationFrame(el.__dsRaf);
    clearTimeout(el.__dsEnd);
    const dur = parseFloat(getComputedStyle(el).getPropertyValue("--dur-count")) || 800, t0 = performance.now();
    const tick = (now) => {
      const t = Math.max(0, Math.min(1, (now - t0) / dur)); // 첫 프레임 시각이 t0보다 앞서도 음수가 되지 않게
      el.textContent = t < 1 ? numText(c, c.target * (1 - Math.pow(1 - t, 3))) : c.txt; // 끝에서 느리게(이즈 아웃)
      if (t < 1) el.__dsRaf = requestAnimationFrame(tick);
    };
    el.__dsRaf = requestAnimationFrame(tick);
    // 탭이 뒤로 가거나 프레임이 밀려도 시간이 지나면 반드시 최종값을 보여 준다
    el.__dsEnd = setTimeout(() => { cancelAnimationFrame(el.__dsRaf); el.textContent = c.txt; }, dur + 100);
  }
  function initCountup(el) { if (reduced()) return; armCount(el); whenVisible(el, () => playCount(el)); }

  /* 진행 링: style="--p:86"을 최종값으로 기억해 두고 0부터 채운다 */
  const ringTarget = (el) => { if (el.__dsP == null) el.__dsP = parseFloat(el.style.getPropertyValue("--p")) || 0; return el.__dsP; };
  function armRing(el) { ringTarget(el); el.style.transition = "none"; el.style.setProperty("--p", "0"); void el.offsetWidth; el.style.transition = ""; }
  const playRing = (el) => requestAnimationFrame(() => el.style.setProperty("--p", String(ringTarget(el))));
  function initRing(el) { if (reduced()) return; armRing(el); whenVisible(el, () => playRing(el)); }

  /* 순차 등장 */
  function initStagger(el) {
    Array.from(el.children).forEach((k, i) => k.style.setProperty("--i", String(Math.min(i, 12))));
    if (reduced()) return;
    el.classList.add("is-armed");
    whenVisible(el, () => el.classList.add("is-in"));
  }

  /* 다시 보기: 영역 안의 숫자·링·순차 등장을 처음부터 */
  function replay(root) {
    if (!root || reduced()) return;
    within(root, '[data-ds="stagger"]').forEach((el) => { el.classList.remove("is-in"); void el.offsetWidth; el.classList.add("is-in"); });
    within(root, '[data-ds="ring"]').forEach((el) => { armRing(el); playRing(el); });
    within(root, "[data-ds-countup]").forEach(playCount);
    within(root, ".mask-reveal .line > span").forEach((el) => { el.style.animation = "none"; void el.offsetWidth; el.style.animation = ""; });
  }

  /* 번호 단계: i번째가 현재, 그 앞은 끝남. i = 단계 수면 모두 끝남 */
  function stepOf(el) {
    if (el.__dsStep != null) return el.__dsStep;
    const items = $$(":scope > li", el), i = items.findIndex((li) => li.classList.contains("is-current"));
    return i > -1 ? i : items.filter((li) => li.classList.contains("is-done")).length;
  }
  function setStep(el, i) {
    const items = $$(":scope > li", el), n = items.length;
    i = Math.max(0, Math.min(n, i));
    items.forEach((li, k) => {
      li.classList.toggle("is-done", k < i);
      li.classList.toggle("is-current", k === i);
      if (k === i) li.setAttribute("aria-current", "step"); else li.removeAttribute("aria-current");
    });
    el.__dsStep = i;
    emit(el, "ds:step", { index: i, total: n });
  }

  /* 탭·세그먼트: 고른 칸 표시가 미끄러져 옮겨 간다 */
  function initIndicator(g) {
    if (g.__dsInd) return;
    g.__dsInd = true;
    const ind = doc.createElement("span");
    ind.className = "seg-ind is-instant";
    ind.setAttribute("aria-hidden", "true");
    g.appendChild(ind);
    g.classList.add("has-ind");
    const seg = g.classList.contains("segmented");
    let shown = false;
    function place() {
      const b = $('[role="tab"][aria-selected="true"]', g);
      if (!b || !b.offsetWidth) { ind.style.opacity = "0"; shown = false; return; }
      if (!shown) ind.classList.add("is-instant"); // 처음 보일 때는 미끄러지지 않고 제자리에
      ind.style.opacity = "";
      ind.style.width = b.offsetWidth + "px";
      if (seg) { ind.style.height = b.offsetHeight + "px"; ind.style.transform = "translate(" + b.offsetLeft + "px," + b.offsetTop + "px)"; }
      else ind.style.transform = "translateX(" + b.offsetLeft + "px)";
      shown = true;
      if (ind.classList.contains("is-instant")) { void ind.offsetWidth; requestAnimationFrame(() => ind.classList.remove("is-instant")); }
    }
    new MutationObserver(place).observe(g, { subtree: true, attributes: true, attributeFilter: ["aria-selected"] });
    if ("ResizeObserver" in window) { const ro = new ResizeObserver(place); ro.observe(g); $$('[role="tab"]', g).forEach((b) => ro.observe(b)); }
    place();
  }

  /* 고정 바: 붙었을 때만 .is-stuck */
  const stickies = [];
  function checkSticky() {
    stickies.forEach((el) => {
      const top = parseFloat(getComputedStyle(el).top) || 0, r = el.getBoundingClientRect();
      let scrolled = window.scrollY > 0;
      for (let p = el.parentElement; !scrolled && p; p = p.parentElement) if (p.scrollTop > 0) scrolled = true;
      el.classList.toggle("is-stuck", scrolled && r.top <= top + 0.5);
    });
  }
  let stickyRaf = 0;
  doc.addEventListener("scroll", () => { if (!stickyRaf) stickyRaf = requestAnimationFrame(() => { stickyRaf = 0; checkSticky(); }); }, { passive: true, capture: true });
  function initSticky(el) { stickies.push(el); checkSticky(); }

  /* 접혀 사라짐 · 되돌리기 */
  const BOX = ["height", "opacity", "transition", "overflow", "paddingTop", "paddingBottom", "marginTop", "marginBottom"];
  const clearBox = (el) => BOX.forEach((k) => { el.style[k] = ""; });
  function collapse(el, done) {
    const finish = () => { el.hidden = true; clearBox(el); el.classList.remove("is-removing"); if (done) done(); };
    el.classList.add("is-removing");
    if (reduced()) { finish(); return; }
    if (el.tagName === "TR") { el.style.transition = "opacity var(--dur) var(--ease)"; el.style.opacity = "0"; }
    else {
      el.style.height = el.offsetHeight + "px"; el.style.overflow = "hidden"; void el.offsetHeight;
      el.style.transition = "height var(--dur-slow) var(--ease-out), padding var(--dur-slow) var(--ease-out), margin var(--dur-slow) var(--ease-out), opacity var(--dur) var(--ease)";
      Object.assign(el.style, { height: "0px", opacity: "0", paddingTop: "0px", paddingBottom: "0px", marginTop: "0px", marginBottom: "0px" });
    }
    setTimeout(finish, 320);
  }
  function expand(el) {
    el.hidden = false;
    if (reduced()) return;
    if (el.tagName === "TR") {
      el.style.opacity = "0"; void el.offsetWidth;
      el.style.transition = "opacity var(--dur) var(--ease)"; el.style.opacity = "";
    } else {
      const cs = getComputedStyle(el), to = { height: el.offsetHeight + "px", paddingTop: cs.paddingTop, paddingBottom: cs.paddingBottom, marginTop: cs.marginTop, marginBottom: cs.marginBottom };
      Object.assign(el.style, { overflow: "hidden", height: "0px", opacity: "0", paddingTop: "0px", paddingBottom: "0px", marginTop: "0px", marginBottom: "0px" });
      void el.offsetHeight;
      el.style.transition = "height var(--dur-slow) var(--ease-out), padding var(--dur-slow) var(--ease-out), margin var(--dur-slow) var(--ease-out), opacity var(--dur) var(--ease) 80ms";
      Object.assign(el.style, to, { opacity: "" });
    }
    setTimeout(() => clearBox(el), 360);
  }
  function removeWithUndo(el, msg, ms) {
    let undone = false;
    collapse(el, () => emit(el, "ds:remove", {}));
    toast(msg || "지웠습니다", null, { label: "되돌리기", onClick() { undone = true; expand(el); emit(el, "ds:restore", {}); } }, ms || 5000);
    // 되돌리지 않으면 토스트가 사라진 뒤 실제로 지운다. 서버 삭제는 ds:commit에서 한다
    setTimeout(() => { if (!undone) { emit(el, "ds:commit", {}); el.remove(); } }, (ms || 5000) + 400);
  }

  /* 확대 전환: 같은 view-transition-name을 가진 요소가 제자리에서 커지며 이어진다 */
  function transition(update) {
    if (!doc.startViewTransition || reduced()) { update(); return Promise.resolve(); }
    return doc.startViewTransition(update).finished.catch(() => {});
  }

  /* ---------- 크기 단계: 보통(md)·크게(lg)·아주 크게(xl) ---------- */
  const SIZES = ["md", "lg", "xl"];
  function setSize(sz, quiet) {
    if (SIZES.indexOf(sz) < 0) sz = "md";
    if (sz === "md") doc.documentElement.removeAttribute("data-size"); else doc.documentElement.setAttribute("data-size", sz);
    try { localStorage.setItem("ds-size", sz); } catch (e) { /* 저장이 막혀도 화면은 바뀐다 */ }
    $$("[data-ds-size]").forEach((b) => {
      const on = b.getAttribute("data-ds-size") === sz;
      if (b.getAttribute("role") === "tab") b.setAttribute("aria-selected", String(on)); else b.setAttribute("aria-pressed", String(on));
    });
    if (!quiet) emit(doc.documentElement, "ds:size", { size: sz });
  }
  function storedSize() { try { return localStorage.getItem("ds-size"); } catch (e) { return null; } }

  /* ---------- 위임 클릭: 트리거·대화상자·탭·칩·토스트 ---------- */
  doc.addEventListener("click", (e) => {
    const trig = e.target.closest("[data-ds-trigger]");
    if (trig) { const w = trig.closest(".ds-pop"); if (w) setOpen(w, popOf(w).hidden); }

    const open = e.target.closest("[data-ds-open]");
    if (open) {
      const d = doc.getElementById(open.getAttribute("data-ds-open"));
      if (d && d.showModal && !d.open) { d.showModal(); emit(d, "ds:shown"); }
    }
    const close = e.target.closest("[data-ds-close]");
    if (close) { const d = close.closest("dialog"); if (d) d.close(close.getAttribute("data-ds-close") || ""); }
    if (e.target.tagName === "DIALOG") {
      const r = e.target.getBoundingClientRect();
      if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) e.target.close();
    }

    const tst = e.target.closest("[data-ds-toast]");
    if (tst) toast(tst.getAttribute("data-ds-toast"), tst.getAttribute("data-tone"));

    const dis = e.target.closest("[data-ds-dismiss]");
    if (dis) { const a = dis.closest(".alert"); if (a) a.remove(); }

    const rev = e.target.closest("[data-ds-reveal]");
    if (rev) {
      const inp = $("input", rev.parentNode), show = inp.type === "password";
      inp.type = show ? "text" : "password";
      rev.textContent = show ? "숨기기" : "보기";
      rev.setAttribute("aria-pressed", String(show));
    }
    const clr = e.target.closest("[data-ds-clear]");
    if (clr) { const inp = $("input", clr.parentNode); inp.value = ""; inp.focus(); emit(inp, "input"); }

    const step = e.target.closest(".stepper [data-step]");
    if (step) {
      const inp = $("input", step.parentNode);
      step.getAttribute("data-step") === "1" ? inp.stepUp() : inp.stepDown();
      inp.dispatchEvent(new Event("input", { bubbles: true }));
    }
    const unsel = e.target.closest("[data-ds-clear-selection]");
    if (unsel) { const t = doc.getElementById(unsel.closest("[data-ds-bulk-for]").getAttribute("data-ds-bulk-for")); if (t) emit(t, "ds:clear"); }

    const tab = e.target.closest('[role="tab"]');
    if (tab) { const g = tab.closest('[role="tablist"]'); if (g && !g.hasAttribute("data-ds-manual")) $$('[role="tab"]', g).forEach((x) => x.setAttribute("aria-selected", String(x === tab))); }
    const sb = e.target.closest("[data-ds-step]");
    if (sb) {
      const el = doc.getElementById(sb.getAttribute("data-ds-target"));
      if (el) { const v = sb.getAttribute("data-ds-step"), cur = stepOf(el); setStep(el, v === "next" ? cur + 1 : v === "prev" ? cur - 1 : +v); }
    }
    const rm = e.target.closest("[data-ds-remove]");
    if (rm) { const it = rm.closest("[data-ds-item]") || rm.closest("li, tr, .file-item"); if (it) removeWithUndo(it, rm.getAttribute("data-ds-remove")); }
    const szb = e.target.closest("[data-ds-size]");
    if (szb) setSize(szb.getAttribute("data-ds-size"));
    const rp = e.target.closest("[data-ds-replay]");
    if (rp) replay(doc.getElementById(rp.getAttribute("data-ds-replay")));

    const chip = e.target.closest(".chips[data-single] .chip");
    if (chip) $$(".chip", chip.parentNode).forEach((x) => x.setAttribute("aria-pressed", String(x === chip)));
    const mchip = e.target.closest(".chips[data-multi] .chip");
    if (mchip) mchip.setAttribute("aria-pressed", String(mchip.getAttribute("aria-pressed") !== "true"));
  });

  /* ---------- 슬라이더·글자 수 ---------- */
  function initRange(r) {
    const out = r.id && $('[data-ds-output-for="' + r.id + '"]');
    const run = () => {
      const min = +r.min || 0, max = +r.max || 100;
      r.style.setProperty("--val", ((r.value - min) / (max - min)) * 100 + "%");
      if (out) out.textContent = r.value + (r.getAttribute("data-suffix") || "");
    };
    r.addEventListener("input", run);
    run();
  }
  function initCounter(ta) {
    const out = $(".counter", ta.closest(".field") || ta.parentNode), max = ta.getAttribute("maxlength");
    const run = () => { if (out) out.textContent = ta.value.length + (max ? " / " + max : "") + "자"; };
    ta.addEventListener("input", run);
    run();
  }

  /* ---------- 초기화 ---------- */
  const INIT = {
    select: initSelect, multiselect: initMulti, datepicker: initDatepicker, menu: initMenu,
    dropzone: initDropzone, table: initTable, amount: initAmount, "check-group": initCheckGroup,
    calendar: (el) => Calendar(el, { mode: el.getAttribute("data-mode") || "single", value: parse(el.getAttribute("data-value")) }),
    ring: initRing, stagger: initStagger, sticky: initSticky,
  };
  // Compare painted fragments rather than string length. Text nodes yield a
  // rectangle per rendered line, even when a single word wraps at a cell edge.
  function fitsOnOneLine(cell) {
    const range = doc.createRange();
    const walker = doc.createTreeWalker(cell, NodeFilter.SHOW_TEXT);
    const rects = [];
    while (walker.nextNode()) {
      if (!walker.currentNode.textContent.trim()) continue;
      range.selectNodeContents(walker.currentNode);
      for (const rect of range.getClientRects()) {
        if (rect.width && rect.height) rects.push(rect);
      }
    }
    for (const item of cell.querySelectorAll("img, svg, input, select, textarea, canvas, video")) {
      const rect = item.getBoundingClientRect();
      if (rect.width && rect.height) rects.push(rect);
    }
    if (!rects.length) return true;
    const style = getComputedStyle(cell);
    const available = cell.clientWidth - parseFloat(style.paddingLeft) - parseFloat(style.paddingRight);
    let top = -Infinity, bottom = Infinity, left = Infinity, right = -Infinity;
    for (const rect of rects) {
      top = Math.max(top, rect.top);
      bottom = Math.min(bottom, rect.bottom);
      left = Math.min(left, rect.left);
      right = Math.max(right, rect.right);
      if (bottom <= top || right - left > available + 1) return false;
    }
    return true;
  }

  const readingTables = "table.table, [data-ds-document] table";
  const cellResize = typeof ResizeObserver === "function" ? new ResizeObserver(entries => {
    const affected = new Set(entries.map(e => e.target.closest("table")));
    for (const table of affected) if (table && table.isConnected) alignTable(table);
  }) : null;

  function alignTable(table) {
    if (!table.getClientRects().length) {
      if (cellResize) cellResize.observe(table);
      return;
    }
    let spans = [], group = null;
    const changes = [];
    const reportTable = !!table.closest("[data-ds-report]");
    for (const row of table.rows) {
      if (row.parentElement !== group) { group = row.parentElement; spans = []; }
      let col = 0;
      for (const cell of row.cells) {
        while (spans[col] > 0) col++;
        const header = group.tagName === "THEAD" || (cell.tagName === "TH" && cell.scope !== "row" && cell.scope !== "rowgroup");
        const fixedLabel = reportTable ? cell.tagName === "TH" : col === 0;
        let kind = header ? "header" : fixedLabel ? "first" : "long";
        if (kind === "long") {
          if (cellResize) cellResize.observe(cell);
          if (fitsOnOneLine(cell)) kind = "short";
        }
        if (cell.dataset.dsCell !== kind) changes.push([cell, kind]);
        for (let n = 0; n < cell.colSpan; n++) spans[col + n] = cell.rowSpan || Infinity;
        col += cell.colSpan;
      }
      spans = spans.map(v => v - 1);
    }
    for (const [cell, kind] of changes) cell.dataset.dsCell = kind;
  }

  function refreshTableLines() { doc.querySelectorAll(readingTables).forEach(alignTable); }
  doc.addEventListener("ds:size", refreshTableLines);
  if (!cellResize) window.addEventListener("resize", refreshTableLines);
  if (doc.fonts) {
    doc.fonts.ready.then(refreshTableLines);
    doc.fonts.addEventListener("loadingdone", refreshTableLines);
  }
  // The report index follows the actual chapter headings, including changed titles.
  // Keep every option readable in print and when scripting is disabled.
  function initReportChoices(group) {
    const options = [...group.querySelectorAll(":scope > .report-options > button[aria-controls]")];
    const panels = options.map(option => doc.getElementById(option.getAttribute("aria-controls")));
    if (!options.length || panels.some(p => !p || p.parentElement !== group)) return;
    const select = index => {
      options.forEach((button, i) => {
        button.setAttribute("aria-pressed", String(i === index));
        panels[i].classList.toggle("is-selected", i === index);
      });
    };
    if (!group.hasAttribute("data-ds-ready")) {
      options.forEach((button, index) => {
        button.addEventListener("click", () => select(index));
        button.addEventListener("keydown", event => {
          let next;
          if (event.key === "ArrowRight") next = (index + 1) % options.length;
          else if (event.key === "ArrowLeft") next = (index + options.length - 1) % options.length;
          else if (event.key === "Home") next = 0;
          else if (event.key === "End") next = options.length - 1;
          else return;
          event.preventDefault();
          select(next);
          options[next].focus();
        });
      });
    }
    select(Math.max(0, options.findIndex(o => o.getAttribute("aria-pressed") === "true")));
    group.setAttribute("data-ds-ready", "");
  }


  function initReport(report) {
    report.querySelectorAll("[data-report-choices]").forEach(initReportChoices);
    const toc = report.querySelector(".report-toc");
    if (!toc) return;
    const chapters = [...report.querySelectorAll(":scope > article > section > h2")];
    const dashboard = report.dataset.dsReport === "dashboard";
    const overview = report.querySelector(":scope > article > .report-cover[data-toc]");
    if (dashboard && overview) chapters.unshift(overview);
    const compact = window.matchMedia("(max-width: 880px)");
    const details = doc.createElement("details");
    const summary = doc.createElement("summary");
    summary.textContent = "목차";
    details.append(summary);
    const official = report.dataset.dsOutline === "official";
    let chapterNo = 0, attachNo = 0;
    const links = chapters.map((heading, index) => {
      if (!heading.id) {
        let id = "ds-chapter-" + (index + 1);
        while (doc.getElementById(id)) id += "-1";
        heading.id = id;
      }
      const link = doc.createElement("a");
      link.href = "#" + encodeURIComponent(heading.id);
      const number = doc.createElement("span");
      if (dashboard && heading.dataset.icon) {
        const icon = doc.getElementById(heading.dataset.icon);
        if (icon && icon.localName === "symbol") {
          const svg = doc.createElementNS("http://www.w3.org/2000/svg", "svg");
          const use = doc.createElementNS(svg.namespaceURI, "use");
          use.setAttribute("href", "#" + icon.id);
          svg.setAttribute("aria-hidden", "true");
          svg.append(use);
          link.append(svg);
        }
      }
      if (heading !== overview) {
        if (official) {
          number.textContent = heading.closest("[data-ds-attach]") ? "붙임" + ++attachNo + " " : (["Ⅰ", "Ⅱ", "Ⅲ", "Ⅳ", "Ⅴ", "Ⅵ", "Ⅶ", "Ⅷ", "Ⅸ", "Ⅹ", "Ⅺ", "Ⅻ"][chapterNo++] || chapterNo) + ". ";
        } else number.textContent = String(index + (dashboard && overview ? 0 : 1)).padStart(2, "0") + " ";
        link.append(number);
      }
      link.append(heading.dataset.toc || heading.textContent);
      details.append(link);
      return link;
    });
    const status = doc.createElement("div");
    const progress = doc.createElement("progress");
    const percent = doc.createElement("output");
    const brand = toc.querySelector(":scope > .report-brand");
    toc.replaceChildren(details);
    if (dashboard) {
      if (brand) toc.prepend(brand);
      status.className = "report-status";
      progress.className = "report-progress";
      progress.max = 100;
      progress.setAttribute("aria-label", "읽은 위치");
      percent.setAttribute("aria-hidden", "true");
      status.append("읽은 위치", percent, progress);
      toc.append(status);
    }
    const sizeMenu = () => { details.open = !compact.matches; };
    sizeMenu();
    const highlight = () => {
      if (!report.isConnected) { report.__dsCleanup(); return; }
      if (dashboard) {
        const rect = report.getBoundingClientRect();
        const value = Math.round(100 * Math.min(1, Math.max(0, -rect.top / Math.max(1, rect.height - window.innerHeight))));
        if (percent.textContent !== value + "%") {
          progress.value = value;
          percent.textContent = value + "%";
        }
      }
      const atEnd = window.scrollY > 0 && window.scrollY + window.innerHeight >= doc.documentElement.scrollHeight - 1;
      const current = atEnd ? chapters.length - 1 : Math.max(0, chapters.findLastIndex(h => h.getBoundingClientRect().top <= 110));
      links.forEach((link, i) => {
        if (i === current) link.setAttribute("aria-current", "location");
        else link.removeAttribute("aria-current");
      });
      if (links.length) summary.textContent = compact.matches ? "목차　" + links[current].textContent : "목차";
    };
    details.addEventListener("click", event => {
      if (compact.matches && event.target.closest("a")) details.open = false;
    });
    if (report.__dsCleanup) report.__dsCleanup();
    const onSize = () => { sizeMenu(); highlight(); };
    compact.addEventListener("change", onSize);
    window.addEventListener("scroll", highlight, { passive: true });
    window.addEventListener("resize", highlight);
    report.__dsCleanup = () => {
      compact.removeEventListener("change", onSize);
      window.removeEventListener("scroll", highlight);
      window.removeEventListener("resize", highlight);
    };
    highlight();
  }

  let printTheme;
  window.addEventListener("beforeprint", () => {
    const reports = doc.querySelectorAll("[data-ds-report]");
    if (reports.length && printTheme === undefined) {
      printTheme = doc.documentElement.getAttribute("data-theme");
      doc.documentElement.setAttribute("data-theme", "light");
      reports.forEach(report => report.setAttribute("data-ds-printing", ""));
    }
    refreshTableLines();
  });
  window.addEventListener("afterprint", () => {
    if (printTheme !== undefined) {
      if (printTheme === null) doc.documentElement.removeAttribute("data-theme");
      else doc.documentElement.setAttribute("data-theme", printTheme);
      printTheme = undefined;
      doc.querySelectorAll("[data-ds-printing]").forEach(report => report.removeAttribute("data-ds-printing"));
    }
    refreshTableLines();
  });


  function initReadingLayout(root) {
    within(root || doc, "[data-ds-report]").forEach(initReport);
    within(root || doc, readingTables).forEach(alignTable);
    within(root || doc, "[data-ds-figure]").forEach(el => {
      if (el.dataset.dsFigure === "diagram") {
        el.querySelectorAll("[data-ds-part]").forEach((part, i) => {
          part.style.setProperty("--ds-part-index", Math.min(i, 8));
        });
      }
      if (el.hasAttribute("data-ds-seen") || el.__dsFigureArmed || reduced()) return;
      el.__dsFigureArmed = true;
      whenVisible(el, () => el.setAttribute("data-ds-seen", ""));
    });
  }

  function init(root) {
    initReadingLayout(root);
    $$("[data-ds]", root).forEach((el) => {
      if (el.__ds) return;
      const fn = INIT[el.getAttribute("data-ds")];
      if (fn) { el.__ds = true; fn(el); }
    });
    $$("input.range", root).forEach((r) => { if (!r.__ds) { r.__ds = true; initRange(r); } });
    $$("textarea[data-ds-counter]", root).forEach((t) => { if (!t.__ds) { t.__ds = true; initCounter(t); } });
    $$("dialog.palette", root).forEach((d) => { if (!d.__ds) { d.__ds = true; initPalette(d); } });
    $$('.segmented[role="tablist"], .tabs[role="tablist"]', root).forEach(initIndicator);
    $$("[data-ds-countup]", root).forEach((el) => { if (!el.__dsc) { el.__dsc = true; initCountup(el); } });
  }

  window.ds = { init, toast, Calendar, HOLIDAYS, fmt, fmtRange, iso, parse, today, setStep, replay, removeWithUndo, transition, countUp: playCount, setSize };
  // 기억해 둔 크기 단계를 되살린다(html에 data-size가 이미 있으면 그것을 따른다)
  setSize(doc.documentElement.getAttribute("data-size") || storedSize() || "md", true);
  if (doc.readyState === "loading") doc.addEventListener("DOMContentLoaded", () => init());
  else init();
})();
