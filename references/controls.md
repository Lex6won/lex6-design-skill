# 폼·도구 부품 (v1.2)

실물: [preview.html](../preview.html) `#controls` 화면. 모양은 [components.css](../components.css), 동작은 [components.js](../components.js).
순수 HTML·Jinja 프로젝트는 세 파일(tokens.css, components.css, components.js)을 복사해 아래 마크업을 그대로 쓴다. React·Vue는 같은 클래스명을 컴포넌트로 옮기고, 키보드·포커스 처리는 Radix UI·Headless UI 같은 접근성 라이브러리에 맡긴다.

## 0. 무엇을 고를까

| 상황 | 부품 |
|---|---|
| 고를 것 2~5개, 하나만 | 라디오 (설명이 필요하면 선택 카드) |
| 고를 것 6개 이상, 하나만 | 선택 상자 (10개 이상이면 검색 넣기) |
| 여러 개 고르기, 항목 적음 | 체크박스 |
| 여러 개 고르기, 항목 많음(사람·부서) | 다중 선택(태그) |
| 켜고 끄면 바로 적용 | 스위치 |
| 저장 버튼을 눌러야 적용 | 체크박스 |
| 범위 안의 대략적인 값 | 슬라이더(값을 옆에 숫자로 표시) |
| 작은 정수(인원·수량) | 숫자 증감 |
| 날짜 하나 | 날짜 고르기 |
| 조회 기간 | 기간 고르기 + 바로가기(이번 주·이번 달·지난달·최근 30일·이번 분기) |
| 시간 | 30분 단위 선택 상자(못 쓰는 시간은 비활성 + 이유) |
| 일정 한눈에 | 월간 일정 달력 |
| 되돌릴 수 없는 행동 | 확인 대화상자 |
| 목록을 떠나지 않고 자세히 보기·간단 수정 | 오른쪽 서랍 |
| 행동 3개 이상이 한 곳에 몰림 | 더 보기 메뉴 |
| 메뉴가 많은 업무 도구 | 명령 찾기(Ctrl+K) |

## 1. 입력
- 라벨은 위, 도움말은 아래 13px `--text-3`, 오류는 같은 자리에 `--danger` + `aria-invalid="true"` + `aria-describedby`.
- 필수는 라벨에 `.req`(빨간 *). 선택 입력이 소수라면 반대로 "(선택)"이라고 쓴다.
- 읽기 전용은 `readonly`(옅은 회색 바탕), 쓸 수 없음은 `disabled`(더 흐림). 이유를 도움말에 쓴다.
- 단위·아이콘·지우기·보기 버튼은 `.input-group` 안의 `.addon`으로 붙인다.
- 금액은 `data-ds="amount"`를 단다. 천 단위 쉼표를 넣고 도움말에 "1억 2,500만 원"처럼 한글 단위를 보여 준다.
- 글자 수 제한은 `maxlength` + `data-ds-counter` + `.counter`("67 / 200자").

```html
<div class="field">
  <label class="label req" for="amt">사업비</label>
  <div class="input-group"><input id="amt" data-ds="amount" inputmode="numeric"><span class="addon">원</span></div>
  <span class="hint" data-amount-hint="amt"></span>
</div>
```

## 2. 선택
- 체크·라디오·스위치·선택 카드에서 **선택된 상태는 하늘색(`--accent`)**이다. "강조 버튼은 화면당 하나" 규칙은 행동 버튼에만 적용한다.
- 체크박스 묶음 맨 위의 전체 선택은 `data-ds="check-group"` + `data-check-all`. 일부만 고르면 ‘−’로 바뀐다.
- 라디오 묶음은 `fieldset.fieldset` + `legend.label`. 기본값을 하나 골라 둔다.
- 스위치는 라벨을 왼쪽, 손잡이를 오른쪽에 둔다(`.switch-list`로 줄 맞춤).

선택 상자:
```html
<div class="field"><span class="label" id="l-dept">부서</span>
  <div class="ds-pop" data-ds="select">
    <button type="button" class="select-trigger" data-ds-trigger aria-haspopup="listbox" aria-expanded="false" aria-labelledby="l-dept">
      <span class="value placeholder">부서를 고르세요</span><svg class="icon icon-sm caret">…</svg></button>
    <div class="popover" hidden>
      <!-- 선택: 검색 --><div class="popover-search"><div class="input-group"><input placeholder="부서 이름 검색"></div></div>
      <ul class="listbox" role="listbox" aria-labelledby="l-dept">
        <li class="list-group-label" role="presentation">디지털정책과</li>
        <li role="option" class="option" aria-selected="false">스마트행정팀<span class="sub">12명</span></li>
        <li role="option" class="option" aria-disabled="true">감사담당관<span class="sub">권한 없음</span></li>
      </ul>
    </div>
    <input type="hidden" name="dept">
  </div>
</div>
```
- 값이 바뀌면 `ds:change` 이벤트(`detail.value`, `detail.label`)가 난다. 필터 바처럼 "상태: 전체"로 보이게 하려면 `data-prefix="상태: "`를 단다.
- 다중 선택은 `data-ds="multiselect"`, `.tag-input` 안의 input + `aria-multiselectable="true"` 목록. 항목에 `data-label`을 단다.

## 3. 날짜·시간
- **한국 달력 관례**: 한 주는 일요일부터 시작한다. 일요일·공휴일은 `--danger`, 토요일은 `--text-accent`, 오늘은 숫자 아래 점이다. 선택한 날은 진한 하늘색 칸(`--accent-strong`, 흰 글자), 기간 사이는 옅은 하늘색이다.
- **표기**: 입력칸에는 "2026. 11. 27.(금)", 기간은 "2026. 11. 1.(일) ~ 11. 21.(토)"(같은 해면 끝 날짜의 연도를 뺀다). 서버로는 ISO(`2026-11-27`)를 hidden input으로 보낸다.
- **공휴일**: components.js의 `HOLIDAYS`는 2026년 예시다. 실제 서비스는 공공데이터포털 "한국천문연구원 특일 정보" API로 받아 `ds.HOLIDAYS`에 채운다. 임시공휴일은 수시로 지정되므로 코드에 고정해 두지 않는다.
- 날짜 하나는 고르는 즉시 닫힌다. 기간은 "적용"을 눌러야 닫힌다(두 번 눌러야 끝나는 동작이라 실수를 막는다).
- 키보드: 방향키로 하루·한 주씩 옮기고, Enter로 고르고, Esc로 닫는다.
- 고를 수 없는 날은 `data-min="2026-11-21"`처럼 막는다(취소선 + 흐림).
- 월간 일정 달력의 일정 색은 세 가지만 쓴다: 회색(기본), 하늘색(내 일정·중요), 빨강(기한). 좁은 화면에서는 일정이 색 막대로 줄어든다.

```html
<div class="ds-pop" data-ds="datepicker" data-mode="range" data-start="2026-11-01" data-end="2026-11-21">
  <button type="button" class="select-trigger" data-ds-trigger aria-haspopup="dialog" aria-expanded="false">
    <span class="value placeholder">기간을 고르세요</span><svg class="icon icon-sm trail">(달력)</svg></button>
  <div class="popover range-pop" hidden role="dialog" aria-label="기간 고르기">
    <div class="presets"><button type="button" data-preset="week">이번 주</button>…</div>
    <div><div class="cal-mount"></div>
      <div class="cal-foot"><button class="btn btn-ghost btn-sm" data-cal-action="clear">지우기</button>
        <button class="btn btn-primary btn-sm" data-cal-action="apply">적용</button></div></div>
  </div>
  <input type="hidden" name="from"><input type="hidden" name="to">
</div>
```

## 4. 파일
- 끌어다 놓기 영역 `data-ds="dropzone"`(안에 `input type="file"`). 허용 형식과 용량을 영역 안에 미리 쓴다("HWPX · PDF · XLSX · 파일당 20MB까지").
- 파일을 고르면 `ds:files` 이벤트(`detail.files`)가 난다. 실제 전송은 앱이 맡고, `.file-item` + `.progress`로 진행률을 보여 준다. 끝나면 `.progress--success`.
- 실패하면 그 줄에 이유와 해결 방법을 쓴다. "오류"라고만 쓰지 않는다.

## 5. 탐색·메뉴
- 경로(`.breadcrumb`): 마지막 칸은 현재 화면이라 링크가 아니다(`aria-current="page"`).
- 단계(`.wizard`): 끝난 단계와 현재 단계는 하늘색 막대, 남은 단계는 회색. 4~5단계까지만 둔다.
- 쪽 번호(`.pagination`): "전체 1,284건 중 1–20"을 함께 쓰고, 한 쪽 개수 선택(20/50/100)을 둔다. 현재 쪽은 흰 바탕 + 테두리다.
- 더 보기 메뉴(`data-ds="menu"`): 항목은 동사로 쓰고, 위험한 항목은 구분선 아래 맨 끝에 `.danger`로 둔다. 항목에 `data-ds-open`을 달면 대화상자가 열린다.
- 명령 찾기(`dialog.palette#palette`): 페이지에 두면 어디서나 Ctrl/⌘+K로 열린다. 묶음은 "이동"과 "할 일" 두 가지다.

## 6. 알림·상태
| 종류 | 언제 | 규칙 |
|---|---|---|
| 배너 `.alert--info/success/warning/danger` | 화면에 머물러야 하는 안내 | 무채색 바탕에 아이콘만 의미색을 쓴다. 실패만 옅은 빨강 바탕. 제목 한 줄과 설명 한 줄, 필요하면 행동 버튼 하나 |
| 토스트 `ds.toast("저장했습니다","success")` | 방금 끝난 일의 결과 | 과거형으로 쓰고 2.6초 뒤 사라진다. 실패 안내에는 다시 시도하는 방법을 쓴다 |
| 말풍선 `data-tip` | 아이콘만 있는 버튼 | 반드시 `aria-label`도 함께 단다 |
| 스피너 `.spinner` | 버튼 안 작업, 2초 미만 | 버튼은 `is-loading` + "저장 중"으로 바꾼다 |
| 뼈대 `.skeleton` | 목록·카드 불러오기, 2초 이상 | 실제 배치와 같은 모양으로 둔다 |
| 진행률 `.progress` | 단계·업로드처럼 끝이 있는 일 | 숫자("2 / 3")를 함께 쓴다 |
| 빈 상태 `.empty` | 결과 없음, 처음 사용 | 무엇이 비었는지와 무엇을 하면 채워지는지를 쓰고, 행동 버튼 하나를 둔다 |

## 7. 대화상자·서랍
- 네이티브 `<dialog>`를 쓴다(포커스 가두기와 Esc 처리를 브라우저가 해 준다). `data-ds-open="id"`로 열고 `data-ds-close`로 닫는다. 바깥을 누르면 닫힌다.
- **대화상자는 `<body>` 바로 아래에 둔다.** 숨겨진 부모(`hidden`, `display:none`) 안에 두면 열리지 않는다.
- 확인 대화상자: 제목은 질문("초안을 삭제할까요?"), 본문은 결과와 되돌리는 방법, 버튼은 행동 이름("삭제")으로 쓴다. 위험한 행동은 `btn-danger`.
- 입력이 있는 대화상자는 `<form method="dialog">`로 만들고, 제출할 때 검증해서 비었으면 막는다.
- 서랍: 폭 460px, 머리(제목·상태)·본문(설명 목록·타임라인)·바닥(행동 버튼) 세 칸. 바닥의 주요 버튼이 그 화면의 강조 버튼이다.

## 8. 표·데이터
- 순서: 필터 바 → (행을 고르면) 일괄 작업 바 → 표 → 쪽 번호.
- 필터 바: 검색 + 상태 선택(`data-prefix`) + 기간 + "+ 조건 추가"(점선 칩) + 오른쪽 끝에 "필터 초기화".
- 표 선택: `table#id[data-ds="table"]`의 첫 열에 `.check-cell`을 둔다. 일괄 바는 `data-ds-bulk-for="id"`이고, 고른 건수는 `[data-ds-count]`. 고른 행은 옅은 하늘색이 된다.
- 정렬: 머리글 `th[aria-sort] > button`. 숫자·날짜 칸은 `data-sort="2026-11-18"`처럼 정렬용 값을 단다.
- 금액·수량도 다른 본문 칸과 같은 한 줄 판정으로 정렬(`.num`)과 `tabular-nums`. 문서번호·경로는 `.mono`.
- 표는 반드시 `.table-wrap` 안에 둔다. 좁은 화면에서는 표가 최소 640px를 유지하고 상자 안에서 가로로 스크롤한다. 칸을 줄여 글자가 세로로 꺾이게 두지 않는다. 휴대폰이 주 사용 환경이면 표 대신 카드 목록(`.list-card`)으로 바꾼다.
- 상세 화면의 이름–값은 `.desc-list`, 자주 묻는 질문은 `details.accordion`(첫 항목만 펼쳐 둔다), 참여자는 `.avatar-group`(4명 넘으면 "+n").

## 9. 움직임 (v1.4~1.5)

원칙: 상태가 바뀌는 순간에만 짧게 움직이고, 반복 움직임은 기다리는 동안에만 쓴다. 움직임 줄이기 설정, JS 없음, 인쇄에서는 최종 상태를 바로 보여 준다. 이름표는 SKILL.md 5-2절에 있다.

```html
<!-- AI 생각 중: 무엇을 하는지 글자로 -->
<div class="ai-thinking" role="status"><svg class="icon">…반짝 아이콘…</svg><span class="text-shimmer">민원 248건을 유형별로 나누는 중…</span></div>
<span class="typing-dots" aria-hidden="true"><i></i><i></i><i></i></span> 김민수 님이 쓰는 중

<!-- 진행 링 + 숫자 올라가기: 적힌 값이 최종값이다 -->
<div class="ring" data-ds="ring" style="--p:86"><span data-ds-countup>86</span></div>
<span class="v" data-ds-countup>128,440건</span>   <!-- 쉼표·소수·앞뒤 글자를 그대로 둔다 -->

<!-- 번호 단계 -->
<ol class="progress-steps" id="steps" aria-label="기안 단계">
  <li class="is-done"><span class="step-dot">1</span>기본 정보</li>
  <li class="is-current" aria-current="step"><span class="step-dot">2</span>붙임</li>
  <li><span class="step-dot">3</span>결재선</li>
</ol>
<button data-ds-step="next" data-ds-target="steps">다음</button>   <!-- 또는 ds.setStep(el, 2) → ds:step -->

<!-- 처리 현황: 기다리는 단계만 맥동 -->
<ol class="progress-steps progress-steps--track">
  <li class="is-done"><span class="step-dot"></span>접수<small>11. 18.</small></li>
  <li class="is-current is-waiting" aria-current="step"><span class="step-dot"></span>처리 중<small>기한 11. 25.</small></li>
  <li><span class="step-dot"></span>답변 완료</li>
</ol>

<!-- 마스크 리빌: 랜딩 첫 화면 제목 한 곳에만 -->
<h1 class="display mask-reveal"><span class="line"><span>AI로 만든 서비스,</span></span><span class="line"><span>배포 전에 점검하세요.</span></span></h1>

<!-- 순차 등장(스크롤 리빌): 직계 자식이 차례로 -->
<div class="proj-grid" data-ds="stagger">…카드들…</div>

<!-- 지우기 · 되돌리기 -->
<li class="list-row">… <button class="icon-btn" data-ds-remove="‘초안’을 지웠습니다" aria-label="지우기">…</button></li>
```

| 상황 | 쓸 것 | 주의 |
|---|---|---|
| AI 답을 기다림 | `.ai-thinking` + `.text-shimmer` | 회전 표시만 두지 말고 "무엇을 하는 중"인지 쓴다. 단계가 바뀌면 문구를 바꾼다(“문서 읽는 중” → “요약 쓰는 중”) |
| 상대가 쓰는 중 | `.typing-dots` | 장식이므로 `aria-hidden`, 옆에 글자로 누가 쓰는지 쓴다 |
| 점수·완료율 | `.ring` + `data-ds-countup` | 링 크기는 64(기본)·96(`.ring--lg`). 색은 `--ring-color`로만 바꾼다 |
| 대시보드 숫자 | `data-ds-countup` | 숫자만 감싼다. 단위 글자가 다른 요소에 있으면 숫자 `span`에만 단다(textContent를 바꾸기 때문) |
| 마법사 | `.progress-steps` | 4~5단계까지. 단계 이름은 6자 안쪽. 마지막 단계 버튼은 "상신"·"제출"처럼 행동 이름 |
| 진행 상태 | `.progress-steps--track` / 타임라인 `.is-waiting` | 맥동은 지금 누군가를 기다리는 단계 하나에만 |
| 목록·카드 첫 표시 | `data-ds="stagger"` | 처음 한 번만. 필터를 바꿀 때마다 다시 돌리지 않는다(필요하면 `ds.replay(el)`) |
| 랜딩 블록 스크롤 리빌 | 블록의 부모에 `data-ds="stagger"` | 기능 소개 칸·지원 환경 칸·수치 줄·변경 이력처럼 **카드형 블록**에만. 섹션 제목·본문 문단은 숨기지 않는다. 어두운 띠 안은 차분하게 둔다 |
| 랜딩 첫 화면 제목 | `.mask-reveal` | 페이지에 한 곳. 줄마다 `.line > span`으로 감싼다(줄을 직접 나눈다). 업무 도구·대시보드·폼 화면에는 쓰지 않는다 |
| 지우기 | `data-ds-remove` | 되돌리기 5초 뒤 `ds:commit`이 나면 그때 서버에서 지운다. 되돌릴 수 없는 삭제는 확인 대화상자를 쓴다 |
| 카드 → 상세 | `ds.transition(fn)` | 두 화면의 같은 요소에 같은 `view-transition-name`을 잠깐 준다. 시안의 "확대 전환" 예시 참고 |
| 보기 전환 | `.tabs`·`.segmented`(role="tablist") | 자동. 탭을 JS로 바꿔도 `aria-selected`만 바꾸면 표시가 따라간다 |

이벤트: `ds:step`(`index`, `total`), `ds:remove`(접혀 숨겨짐) · `ds:restore`(되돌림) · `ds:commit`(실제 삭제).

## 10. 빈 화면 9가지

무엇이 비었는지, 무엇을 하면 채워지는지를 쓰고 행동은 하나만 둔다. 마크업은 `.empty`(좁은 칸은 `.empty--compact`) 안에 아이콘 상자 · 제목 `b` · 설명 `p` · `.actions`.

| # | 이유 | 제목 예 | 설명·행동 |
|---|---|---|---|
| 01 | 첫 사용 | 아직 만든 점검이 없습니다 | 채우면 무엇이 생기는지 + **주요 버튼** "저장소 연결" |
| 02 | 검색 결과 없음 | ‘개인정보 영향평과’ 결과가 없습니다 | 찾은 말을 그대로 보여 주고 맞춤법·낱말 줄이기 안내 + "검색어 지우기" |
| 03 | 필터 결과 없음 | 조건에 맞는 문서가 없습니다 | 걸린 조건을 적고 + "필터 초기화" |
| 04 | 오프라인 | 인터넷 연결이 끊겼습니다 | 쓰던 내용이 안전하다는 것부터 + "다시 시도" |
| 05 | 권한 필요 | 결재 알림을 받으려면 허용이 필요합니다 | 왜 필요한지 + 그 자리에서 켜는 스위치 |
| 06 | 모두 완료 | 결재할 문서를 모두 처리했습니다 | 좋은 빈 화면. 버튼 없음, `.empty--done`(체크가 톡) + 아이콘 상자 `data-status="success"` |
| 07 | 삭제 직후 | 목록을 모두 지웠습니다 | 휴지통 보관 기간 + "되돌리기" |
| 08 | 오류 | 목록을 불러오지 못했습니다 | 비어 있는 게 아니라 못 가져온 것. 원인(오류 번호)과 "다시 시도". 아이콘 상자 `data-status="danger"` |
| 09 | 잠김 | 부서장 이상만 볼 수 있습니다 | 누가 볼 수 있는지 + "권한 요청" |

- 아이콘 상자는 무채색 그대로 두고 상태는 모서리 점으로만 표시한다(색 바탕 아이콘 금지 규칙과 같다).
- 오류(08)를 빈 화면(01~03)처럼 보이게 하지 않는다. 사용자는 "자료가 없다"로 오해한다.
