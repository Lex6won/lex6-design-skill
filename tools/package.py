# -*- coding: utf-8 -*-
"""결 디자인 표준 배포 묶음 만들기.

1) integrations/core-rules.md(정본 규칙 하나)에서 도구별 설정 파일을 만든다.
   - integrations/chatgpt-instructions.md      ChatGPT 프로젝트·GPT 지침(붙여넣기)
   - integrations/claude-project-instructions.md  Claude 프로젝트 지침(붙여넣기)
   - integrations/AGENTS.md                     Codex 등 AGENTS.md를 읽는 도구
   - integrations/cursor/gyeol-design.mdc       Cursor 규칙(.cursor/rules/에 복사)
   - integrations/copilot-instructions.md       GitHub Copilot(.github/에 복사)
2) 압축 파일 두 개를 만든다.
   - gyeol-design-system-v<버전>.zip       전체(토큰·부품·시안·문서·도구·연동 파일)
   - gyeol-design-standard-skill-v<버전>.zip  claude.ai '스킬' 올리기용(SKILL.md 이름 gyeol-design-standard)

  python -I tools/package.py <압축 파일을 둘 폴더>
"""
import pathlib
import re
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
INTEG = ROOT / "integrations"
SKIP_DIRS = {".git", "__pycache__", "node_modules"}
SKIP_FILES = {".DS_Store", "Thumbs.db"}


def version():
    m = re.search(r"^# 결 디자인 표준 v([\d.]+)", (ROOT / "SKILL.md").read_text(encoding="utf-8"), re.M)
    if not m:
        sys.exit("SKILL.md 제목에서 버전을 찾지 못했습니다")
    return m.group(1)


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def build_integrations(ver):
    core = (INTEG / "core-rules.md").read_text(encoding="utf-8").strip() + "\n"
    files_note = ("이 대화(프로젝트)에 올린 파일 `tokens.css`, `components.css`, `components.js`, `SKILL.md`, "
                  "`references/controls.md`가 결 디자인 표준의 정본이다. HTML을 만들 때는 이 파일 내용을 그대로 쓰고"
                  "(한 파일로 줄 때는 `<style>`·`<script>`에 넣는다), 값을 지어내지 않는다.\n\n")
    write(INTEG / "chatgpt-instructions.md",
          "<!-- ChatGPT 프로젝트 '지침' 또는 GPT '지침' 칸에 이 파일 내용을 붙여 넣는다. 결 디자인 표준 v%s -->\n\n" % ver
          + files_note + core)
    write(INTEG / "claude-project-instructions.md",
          "<!-- Claude 프로젝트의 '지침(Instructions)' 칸에 붙여 넣는다. 스킬을 쓸 수 있으면 스킬 올리기가 더 낫다. 결 디자인 표준 v%s -->\n\n" % ver
          + files_note + core)
    write(INTEG / "AGENTS.md",
          "<!-- 프로젝트 루트의 AGENTS.md에 이 내용을 넣는다(이미 있으면 '## 화면 디자인' 절로 붙인다). 결 디자인 표준 v%s -->\n\n" % ver
          + "## 화면 디자인\n\n이 저장소의 화면은 결 디자인 표준을 따른다. 표준 파일은 `design/` 폴더(tokens.css·components.css·components.js·variants.css·references/)에 있다.\n\n"
          + core)
    write(INTEG / "cursor" / "gyeol-design.mdc",
          "---\ndescription: 결 디자인 표준 v%s — 화면(웹·업무 도구·대시보드·모바일 앱)을 만들거나 고칠 때 적용\n"
          "globs: [\"**/*.html\", \"**/*.css\", \"**/*.jsx\", \"**/*.tsx\", \"**/*.vue\", \"**/*.svelte\"]\nalwaysApply: false\n---\n\n" % ver
          + "표준 파일은 `design/` 폴더에 있다.\n\n" + core)
    write(INTEG / "copilot-instructions.md",
          "<!-- 저장소의 .github/copilot-instructions.md로 복사한다. 결 디자인 표준 v%s -->\n\n" % ver
          + "표준 파일은 `design/` 폴더에 있다.\n\n" + core)


def walk():
    for p in sorted(ROOT.rglob("*")):
        if p.is_dir() or p.name in SKIP_FILES or any(part in SKIP_DIRS for part in p.relative_to(ROOT).parts):
            continue
        yield p


def make_zips(out_dir, ver):
    out_dir.mkdir(parents=True, exist_ok=True)
    full = out_dir / ("gyeol-design-system-v%s.zip" % ver)
    skill = out_dir / ("gyeol-design-standard-skill-v%s.zip" % ver)
    with zipfile.ZipFile(full, "w", zipfile.ZIP_DEFLATED) as z:
        for p in walk():
            z.write(p, "gyeol-design-system/" + p.relative_to(ROOT).as_posix())
    with zipfile.ZipFile(skill, "w", zipfile.ZIP_DEFLATED) as z:
        for p in walk():
            rel = p.relative_to(ROOT).as_posix()
            if rel == "SKILL.md":
                text = p.read_text(encoding="utf-8").replace("name: design-standard\n", "name: gyeol-design-standard\n", 1)
                z.writestr("gyeol-design-standard/SKILL.md", text)
            else:
                z.write(p, "gyeol-design-standard/" + rel)
    return full, skill


def main():
    if len(sys.argv) < 2:
        sys.exit("사용법: python -I tools/package.py <압축 파일을 둘 폴더>")
    ver = version()
    build_integrations(ver)
    for z in make_zips(pathlib.Path(sys.argv[1]), ver):
        print("만들었습니다:", z, "(%.0f KB)" % (z.stat().st_size / 1024))


if __name__ == "__main__":
    main()
