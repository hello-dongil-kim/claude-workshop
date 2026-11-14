#!/usr/bin/env python3
"""허브 레포 구조 검사. 실패 시 exit 1."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / ".claude/skills"
BANKS = ["lv1", "lv2", "obsidian", "knowledge", "lv3", "lv4"]
FILES = ["README.md", "CATALOG.md", "CHANGELOG.md", "enterprise/precheck.md",
         "leader-kit/ground-rules.md", "leader-kit/metrics-worksheet.md",
         "leader-kit/delegation-list.md", "leader-kit/team-check-20min.md",
         ".claude/skills/self-assessment/SKILL.md", ".claude/skills/lesson-quiz/SKILL.md"]
REPOS = ["claude-workshop-lv1", "claude-workshop-lv2", "claude-workshop-obsidian",
         "claude-workshop-knowledge", "claude-workshop-automation", "claude-workshop-team"]


def main() -> int:
    errors = [f"{f}: 파일 없음" for f in FILES if not (ROOT / f).exists()]
    for bank in BANKS:
        path = SKILLS / "lesson-quiz/references" / f"quiz-{bank}.md"
        if not path.exists():
            errors.append(f"quiz-{bank}.md: 파일 없음")
            continue
        text = path.read_text(encoding="utf-8")
        questions = len(re.findall(r"^## Q\d+", text, re.M))
        answers = text.count("**정답:**")
        if questions < 5 or questions != answers:
            errors.append(f"quiz-{bank}.md: 문항 {questions}, 정답 {answers} (5문항 이상, 같아야 함)")
        if text.count("**다시 볼 곳:**") != questions:
            errors.append(f"quiz-{bank}.md: 문항마다 '다시 볼 곳' 필요")
    quiz = SKILLS / "lesson-quiz/SKILL.md"
    if quiz.exists():
        qt = quiz.read_text(encoding="utf-8")
        errors += [f"lesson-quiz: quiz-{b}.md 라우팅 없음" for b in BANKS if f"quiz-{b}.md" not in qt]
    sa = SKILLS / "self-assessment/SKILL.md"
    if sa.exists():
        st = sa.read_text(encoding="utf-8")
        n = len(re.findall(r"^\| Q\d+ \|", st, re.M))
        if not 8 <= n <= 12:
            errors.append(f"self-assessment: 문항 {n}개 (8~12)")
    readme = ROOT / "README.md"
    if readme.exists():
        rt = readme.read_text(encoding="utf-8")
        errors += [f"README: {r} 링크 없음" for r in REPOS if f"/{r})" not in rt]
    # 문서 안의 상대 링크가 실제 파일을 가리키는지
    for md in ROOT.rglob("*.md"):
        for link in re.findall(r"\]\((?!https?:|#|mailto:)([^)#]+)", md.read_text(encoding="utf-8")):
            if not (md.parent / link).exists():
                errors.append(f"{md.relative_to(ROOT)}: 끊긴 링크 {link}")
    print("\n".join(errors) if errors else "OK: 허브 구조 통과")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
