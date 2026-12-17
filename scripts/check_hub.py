#!/usr/bin/env python3
"""허브 레포 구조 검사. 실패 시 exit 1."""
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / ".claude/skills"
BANKS = ["lv1", "lv2", "obsidian", "knowledge", "lv3", "lv4"]
FILES = ["README.md", "CATALOG.md", "CHANGELOG.md", "enterprise/precheck.md",
         "leader-kit/ground-rules.md", "leader-kit/metrics-worksheet.md",
         "leader-kit/delegation-list.md", "leader-kit/team-check-20min.md",
         ".claude/skills/self-assessment/SKILL.md", ".claude/skills/lesson-quiz/SKILL.md"]
REPOS = ["claude-workshop-lv1", "claude-workshop-lv2", "claude-workshop-obsidian",
         "claude-workshop-knowledge", "claude-workshop-automation", "claude-workshop-team"]


def anchors(md: Path) -> set[str]:
    """GitHub 방식의 제목 앵커. 같은 제목이 겹칠 때 붙는 번호(-1)는 다루지 않는다."""
    text = re.sub(r"^(```|~~~).*?^\1", "", md.read_text(encoding="utf-8", errors="replace"), flags=re.M | re.S)
    heads = re.findall(r"^#{1,6} (.+)$", text, re.M)
    return {re.sub(r"[^\w\- ]", "", h.strip().lower()).replace(" ", "-") for h in heads}


def main() -> int:
    errors = [f"{f}: 파일 없음" for f in FILES if not (ROOT / f).exists()]
    for bank in BANKS:
        path = SKILLS / "lesson-quiz/references" / f"quiz-{bank}.md"
        if not path.exists():
            errors.append(f"quiz-{bank}.md: 파일 없음")
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        parts = re.split(r"^## Q(\d+)\. ", text, flags=re.M)[1:]
        numbers, bodies = parts[::2], parts[1::2]
        if numbers != ["1", "2", "3", "4", "5"]:
            errors.append(f"quiz-{bank}.md: 문항 번호 {numbers} (Q1~Q5가 한 번씩이어야 함)")
        for num, body in zip(numbers, bodies):
            options = re.findall(r"^- ([A-Z])\. ", body, re.M)
            answers = re.findall(r"^\*\*정답:\*\* (\S+)", body, re.M)
            if options != ["A", "B", "C", "D"] or len(answers) != 1 or answers[0] not in options:
                errors.append(f"quiz-{bank}.md Q{num}: 선택지 {options}, 정답 {answers}")
            errors += [f"quiz-{bank}.md Q{num}: '{m}' 1개여야 함" for m in ("해설", "다시 볼 곳")
                       if len(re.findall(rf"^\*\*{m}:\*\* \S", body, re.M)) != 1]
    quiz = SKILLS / "lesson-quiz/SKILL.md"
    if quiz.exists():
        qt = quiz.read_text(encoding="utf-8", errors="replace")
        routes = re.findall(r"^\| `(\w+)` \|[^|\n]*\| `references/quiz-(\w+)\.md` \|", qt, re.M)
        if sorted(routes) != sorted((b, b) for b in BANKS):
            errors.append(f"lesson-quiz: 편과 문제 파일이 한 줄씩 짝지어지지 않음 {routes}")
    sa = SKILLS / "self-assessment/SKILL.md"
    if sa.exists():
        st = sa.read_text(encoding="utf-8", errors="replace")
        n = len(re.findall(r"^\| Q\d+ \|", st, re.M))
        if not 8 <= n <= 12:
            errors.append(f"self-assessment: 문항 {n}개 (8~12)")
    readme = ROOT / "README.md"
    if readme.exists():
        rt = readme.read_text(encoding="utf-8", errors="replace")
        errors += [f"README: {r} 링크 없음" for r in REPOS if f"/{r})" not in rt]
    # 문서 안의 상대 링크가 실제 파일과 제목을 가리키는지, 깨진 글자가 없는지
    for md in ROOT.rglob("*.md"):
        text = md.read_text(encoding="utf-8", errors="replace")
        if "\ufffd" in text:
            errors.append(f"{md.relative_to(ROOT)}: 깨진 글자(U+FFFD)")
        for link, anchor in re.findall(r"\]\((?!https?:|mailto:)([^)#]*)(?:#([^)]+))?\)", text):
            target = md.parent / link if link else md
            if not target.exists():
                errors.append(f"{md.relative_to(ROOT)}: 끊긴 링크 {link}")
            elif anchor and (target.is_dir() or unquote(anchor) not in anchors(target)):
                errors.append(f"{md.relative_to(ROOT)}: 없는 제목 {link}#{anchor}")
    print("\n".join(errors) if errors else "OK: 허브 구조 통과")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
