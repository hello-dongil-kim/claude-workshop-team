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
         "samples/meeting-notes/03-ops-review.md",
         "samples/starter/weekly-actions/SKILL.md", "samples/starter/run-log.md",
         "samples/starter/decision-log.md", "samples/starter/README.md", "README.md"]
EMPTY = "samples/broken/04-empty.md"   # 고장 실습용. 비어 있어야 한다
REQUIRED = {"EXPLAIN": ["🎙️"],
            "EXECUTE": ["✅ **이렇게 되면 성공:**", "**막힐 때:**", STOP_LINE],
            "QUIZ": ["**문제:**", "**적용 문제"]}


def sections(text: str) -> dict[str, str]:
    """코드 블록을 뺀 본문을 '## ' 제목으로 나눈다. 같은 제목이 또 나오면 이름에 #2가 붙는다."""
    out, cur, fenced = {"": ""}, "", False
    for line in text.splitlines():
        if line.startswith("```"):
            fenced = not fenced
            continue
        if fenced:
            continue
        if line.startswith("## "):
            cur = line[3:].strip()
            while cur in out:
                cur += "#2"
            out[cur] = ""
        else:
            out[cur] += line + "\n"
    return out


def check_block(name: str, text: str) -> list[str]:
    errors, sec = [], sections(text)
    if [h for h in sec if h] != ["EXPLAIN", "EXECUTE", "QUIZ"]:
        return [f"{name}: 절이 EXPLAIN → EXECUTE → QUIZ 한 번씩이 아님"]
    for head, marks in REQUIRED.items():
        errors += [f"{name}: {head} 절에 '{m}' 없음" for m in marks if m not in sec[head]]
    # 문항마다 선택지 표와 그 안에 있는 정답 하나
    items = re.split(r"^\*\*(?=문제:|적용 문제)", sec["QUIZ"], flags=re.M)[1:]
    if len(items) != 2:
        errors.append(f"{name}: 퀴즈 {len(items)}문항 (2문항이어야 함)")
    for i, item in enumerate(items, 1):
        choices = re.findall(r"^\| ([A-Z]) \|", item, re.M)
        answers = re.findall(r"^\*\*정답:\*\* ([^\s—]+)", item, re.M)
        if choices != ["A", "B", "C"] or len(answers) != 1 or answers[0] not in choices:
            errors.append(f"{name}: 퀴즈 {i}의 정답 {answers}이 선택지 {choices}와 맞지 않음")
    if len(text.splitlines()) > 140:
        errors.append(f"{name}: {len(text.splitlines())}줄 (140 이하)")
    return errors


def main() -> int:
    errors = []
    for name in BLOCKS:
        path = SKILL / "references" / name
        if not path.exists():
            errors.append(f"{name}: 파일 없음")
            continue
        errors += check_block(name, path.read_text(encoding="utf-8"))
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
    errors += [f"{f}: 없거나 비어 있음" for f in FILES
               if not (ROOT / f).is_file() or not (ROOT / f).stat().st_size]
    if not (ROOT / EMPTY).is_file() or (ROOT / EMPTY).stat().st_size:
        errors.append(f"{EMPTY}: 빈 파일이어야 함")
    # README의 흐름도와 총 소요가 BLOCKS와 같은지
    readme_path = ROOT / "README.md"
    readme = readme_path.read_text(encoding="utf-8") if readme_path.is_file() else ""
    row = re.search(r"^(?:\d+분\s*)+$", readme, re.M)
    if not row or [int(x) for x in re.findall(r"\d+", row.group(0))] != list(BLOCKS.values()):
        errors.append("README.md: 흐름도의 블록별 시간이 BLOCKS와 다름")
    core = sum(m for n, m in BLOCKS.items() if "block6" not in n)
    total = f"**총 소요:** 약 {core}분 ({len(BLOCKS) - 1}블록) + 선택 1블록 {sum(BLOCKS.values()) - core}분"
    if total not in readme or core != 110:
        errors.append(f"README.md: 필수 블록 합계 {core}분과 총 소요가 다름")
    print("\n".join(errors) if errors else "OK: 7블록 구조 통과")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
