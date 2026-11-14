#!/usr/bin/env python3
"""Lv.4 블록 파일 구조 검사. 실패 시 exit 1."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / ".claude/skills/session-team"
# 설계 문서 v0.2.0 §5-4와 같아야 한다
BLOCKS = {
    "block0-assets.md": 10, "block1-rules.md": 20, "block2-plugin.md": 25,
    "block3-shared-folder.md": 15, "block4-ownership.md": 15, "block5-acceptance.md": 25,
    "block6-ground-rules.md": 15,
}
STOP_LINE = '실행이 끝나면 "완료" 또는 "다음"이라고 입력해주세요.'
FILES = ["samples/meeting-notes/01-product-sync.md", "samples/meeting-notes/02-marketing-weekly.md",
         "samples/meeting-notes/03-ops-review.md", "samples/broken/04-empty.md",
         "samples/starter/weekly-actions/SKILL.md", "samples/starter/run-log.md",
         "samples/starter/decision-log.md", "README.md"]
REQUIRED = ["## EXPLAIN", "🎙️", "## EXECUTE", "✅ **이렇게 되면 성공:**",
            "**막힐 때:**", "## QUIZ", "**정답:**", "**적용 문제"]

def main() -> int:
    errors = []
    for name in BLOCKS:
        path = SKILL / "references" / name
        if not path.exists():
            errors.append(f"{name}: 파일 없음")
            continue
        text = path.read_text(encoding="utf-8")
        errors += [f"{name}: '{m}' 없음" for m in REQUIRED if m not in text]
        if text.count("**정답:**") < 2:
            errors.append(f"{name}: 퀴즈 2문항 필요")
        if len(text.splitlines()) > 140:
            errors.append(f"{name}: {len(text.splitlines())}줄 (140 이하)")
        pos = [text.find(h) for h in ("## EXPLAIN", "## EXECUTE", "## QUIZ")]
        if -1 not in pos and pos != sorted(pos):
            errors.append(f"{name}: 절 순서가 EXPLAIN → EXECUTE → QUIZ가 아님")
        if STOP_LINE not in text:
            errors.append(f"{name}: Phase A 종료 문구 없음")
    router = SKILL / "SKILL.md"
    if router.exists():
        rt = router.read_text(encoding="utf-8")
        for name, minutes in BLOCKS.items():
            if f"@references/{name}" not in rt:
                errors.append(f"SKILL.md: {name} 라우팅 없음")
            num = re.search(r"block(\d)", name).group(1)
            row = re.search(rf"^\|\s*{num}\s*\|.*$", rt, re.M)
            if not row or f"~{minutes}분" not in row.group(0):
                errors.append(f"SKILL.md: 시작 표 Block {num} 행에 ~{minutes}분 없음")
        # 템플릿 참조가 실제 파일을 가리키는지
        for ref in set(re.findall(r"templates/([\w./-]+\.md)", "".join(
                p.read_text(encoding="utf-8") for p in SKILL.rglob("*.md")))):
            if not (SKILL / "templates" / ref).exists():
                errors.append(f"templates/{ref}: 참조되지만 없음")
        if "STOP PROTOCOL" not in rt:
            errors.append("SKILL.md: STOP PROTOCOL 없음")
    else:
        errors.append("SKILL.md: 파일 없음")
    errors += [f"{f}: 파일 없음" for f in FILES if not (ROOT / f).exists()]
    core = sum(m for n, m in BLOCKS.items() if "block6" not in n)
    if core != 110:
        errors.append(f"필수 블록 합계 {core}분 (110이어야 함)")
    print("\n".join(errors) if errors else "OK: 7블록 구조 통과")
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main())
