# Block 2: 플러그인으로 묶어 건네기

## EXPLAIN

> 🎙️ **설명 대본 (이대로 말하듯, ≤6줄 — 낭독 금지, 요약만)**
> - 스킬 폴더를 메신저로 보내면 받은 사람은 어디에 둘지부터 막힌다. 그래서 **꾸러미**로 건넨다. 그것이 플러그인이다.
> - 플러그인이 무엇인지는 Lv.2에서 봤다. 여기서는 **내 스킬을 하나 묶어 팀원 한 명에게 실제로 설치시키는 것**까지 한다.
> - 순서는 묶기 → 검사 → 내가 받는 사람 자리에서 돌려 보기 → 팀원 1명이 설치.
> - 플러그인으로 묶으면 명령 이름이 바뀐다. `/weekly-actions`가 `/team-weekly:weekly-actions`가 된다.
> - 플러그인 설치가 막힌 회사라면 공용 폴더에 두고 복사해 쓰는 길로 간다. 그것도 완주다.

> **전제:** Block 1 완료. `team-kit/my-assets/weekly-actions/SKILL.md`가 있다. 기본 경로는 터미널에서 `claude` 명령을 쓸 수 있어야 한다.

### 꾸러미의 모양

```text
team-weekly/                      ← 플러그인 폴더 (이름이 곧 꾸러미 이름)
├── .claude-plugin/
│   └── plugin.json               ← 이름표. 이 폴더에는 이것만 둔다
├── skills/
│   └── weekly-actions/
│       └── SKILL.md              ← 내 스킬 그대로
└── README.md                     ← 받는 사람이 처음 읽는 것
```

이름표(`plugin.json`)에 꼭 있어야 하는 것은 `name` 하나다. 설명과 버전은 받는 사람을 위해 적는다.

```json
{
  "name": "team-weekly",
  "description": "회의 메모를 주간 액션 표로 정리한다",
  "version": "1.0.0",
  "author": { "name": "우리 팀" }
}
```

### 건네는 세 가지 길

| 길 | 받는 사람이 하는 일 | 고친 뒤 새 판을 받으려면 | 맞는 팀 |
| ---- | ---- | ---- | ---- |
| **폴더(또는 zip)로 건넨다** | 받은 폴더를 지정해 Claude Code를 열거나, 자기 스킬 폴더에 둔다 | 다시 받아서 바꿔 넣는다 | 몇 명, 버전 관리를 안 쓰는 팀 — **이 블록의 기본** |
| 팀 마켓플레이스 | 목록을 한 번 등록하고 이름으로 설치한다 | 명령 한 줄로 갱신 (자동 갱신은 기본으로 꺼져 있다) | 버전 관리 저장소를 쓰는 팀 |
| (수동 실행형) 공용 폴더 | 스킬 폴더를 자기 작업 폴더에 복사한다 | 다시 복사한다 | 플러그인 설치가 막힌 회사 |

마켓플레이스는 이 블록에서 만들지 않는다. 팀이 저장소를 쓰게 되면 공식 문서의 "Create a marketplace"를 따라간다. 꾸러미 폴더는 그대로 다시 쓴다.

### 건네기 전에 알아 둘 세 가지

- **플러그인은 설치한 사람의 권한으로 돈다.** 받는 사람은 안에 무엇이 들었는지 알아야 한다. README에 무엇을 읽고 어디에 쓰는지 적는다
- **비밀을 넣지 않는다.** 꾸러미는 복사되는 만큼 퍼진다 (Block 0)
- **버전을 올리지 않으면 고친 줄 모른다.** 폴더로 건네는 길에는 자동 갱신이 없다. 고칠 때마다 `version`을 올리고, 최신본이 어디 있는지를 인계 문서에 적는다 (Block 5)

---

## EXECUTE

다음을 직접 실행해보세요. 먼저 팀원에게 꾸러미를 건넬 허용된 방법(공용 폴더, 메신저 첨부 등)이 있는지 확인한다. 하나도 없으면 꾸러미를 만들지 않고 **(다)** 로 간다. 수동 실행형이면 **(나)** 로 간다. `B2: 배포 보류`면 (나) 맨 끝의 **(다)** 한 줄만 한다.

### (가) 기본 — 플러그인

**Step 1: 묶기**
- Claude에게 요청한다
```
team-kit/team-weekly/ 폴더에 플러그인을 만들어줘.
- .claude-plugin/plugin.json : name은 team-weekly, description 한 줄, version 1.0.0, author name은 "우리 팀"
- skills/weekly-actions/ : team-kit/my-assets/weekly-actions/ 를 그대로 복사 (내용은 고치지 마)
- README.md : 빈 파일로
```
- `team-kit/team-weekly/README.md`는 **내가 쓴다.** 받는 사람 기준으로 다섯 가지를 적는다: 무엇을 하나 / 준비물(빈 작업 폴더, 그 안의 `inbox/`와 회의 메모) / 꾸러미 폴더를 어디에 두고 어떻게 불러오나 / 어느 폴더에서 무슨 명령을 치나 / 결과와 기록이 어디에 생기나

**Step 2: 검사**
- 터미널에서 이 폴더로 와서 실행한다 (또는 Claude에게 "이 명령을 실행해줘")
```
claude plugin validate ./team-kit/team-weekly
```
- **마지막 줄**이 `✔ Validation passed`인지 본다. 그 위에 README·LICENSE·아이콘에 대한 `✘`나 경고가 나올 수 있다. 공개 목록에 올릴 때의 조건이라 지금은 넘어간다

**Step 3: 내가 받는 사람 자리에서**
- `test-run/inbox/` 폴더를 만들고 `samples/meeting-notes/`의 메모 3건을 복사한다
- 터미널에서 `test-run/` 폴더로 가서 꾸러미를 지정해 연다
```
claude --plugin-dir ../team-kit/team-weekly
```
- `/team-weekly:weekly-actions`를 실행한다
- `test-run/drafts/weekly-actions.md`와 `test-run/logs/run-log.md`에 `완료` 한 줄이 생겼는지 본다

**Step 4: 팀원 1명이 설치**
- `team-kit/team-weekly/` 폴더(또는 zip)와 `samples/meeting-notes/`의 메모 3건을 회사가 허용한 방법으로 팀원 한 명에게 보낸다(허용된 방법이 없으면 보내지 않고 (다)로 간다). 보내기 전에 꾸러미 안의 파일 목록을 보고 모르는 파일이 없는지 확인한다. **README만 보고** 해 보라고 한다
- Step 3의 `../team-kit/team-weekly`는 내 폴더 배치다. 팀원은 자기가 꾸러미를 둔 곳을 적는다. 경로에 빈칸이 있으면 따옴표로 감싼다. `--plugin-dir`은 그 대화에만 불러온다. 매번 쓰려면 꾸러미 안의 `skills/weekly-actions/` 폴더를 자기 `~/.claude/skills/` 아래에 복사한다(이때 명령은 `/weekly-actions`다. 회사 설정으로 막혀 있을 수 있다)
- 팀원이 막힌 곳을 듣고 **README를 고친다.** 말로 풀어 주고 끝내지 않는다
- 팀원 폴더의 `logs/run-log.md` 마지막 줄을 받아 `team-kit/teammate-run.md`에 붙여 둔다
- 팀원이 지금 없으면 Step 3까지 하고 `progress.md`에 `B2: 팀원 설치 미완`이라고 적는다. Block 5 인수시험에서 채운다

### (나) 수동 실행형 — 공용 폴더

- `team-kit/team-weekly/` 폴더를 만들고 `team-kit/my-assets/weekly-actions/`를 그 안에 복사한다. README를 (가) Step 1처럼 쓰되, 설치 방법은 "이 `weekly-actions/` 폴더를 자기 작업 폴더의 `.claude/skills/` 아래에 복사한다"로 적는다
- `test-run/.claude/skills/`와 `test-run/inbox/` 폴더를 만든다. 앞쪽에 `weekly-actions/` 폴더를 복사하고 뒤쪽에 메모 3건을 넣는다
- Claude Code에서 `test-run/`을 새로 열고 `/weekly-actions`를 실행해 `완료` 기록을 확인한다
- 회사가 허용한 공용 폴더(없으면 회사가 허용한 다른 전달 방법. 허용된 방법이 하나도 없으면 (다)로 간다)에 `team-weekly/`와 메모 3건을 올리고 팀원 한 명이 README만 보고 따라 하게 한다. 팀원의 기록 마지막 줄을 `team-kit/teammate-run.md`에 붙여 둔다. 팀원이 지금 없으면 (가)처럼 미완이라고 적는다
- **(다) 배포 보류 — 스킬 복사까지 막힌 회사:** 꾸러미를 만들지 않고 팀원에게도 보내지 않는다. `test-run/.claude/skills/`에 `team-kit/my-assets/weekly-actions/`를, `test-run/inbox/`에 메모 3건을 넣고 `test-run/`을 새로 열어 `/weekly-actions`의 `완료` 기록을 확인한 뒤 `progress.md`에 `B2: 배포 보류`라고 적는다

> ✅ **이렇게 되면 성공:** `team-kit/team-weekly/`에 꾸러미와 **내가 쓴 README**가 있다. `test-run/logs/run-log.md`에 받는 사람 자리에서 **이 꾸러미로** 돌린 `완료` 한 줄이 있다. 팀원 1명이 README만 보고 실행한 기록 한 줄이 `team-kit/teammate-run.md`에 있거나, 못 했다면 `progress.md`에 미완이라고 적혀 있다. (다) 경로라면 `test-run/logs/run-log.md`의 `완료` 한 줄과 `B2: 배포 보류`로 충분하다.

**막힐 때:**
- `claude` 명령이 없다고 나오면 데스크톱 앱만 설치됐거나, 설치는 됐는데 터미널이 위치를 모르는 것이다(새 터미널에서 `claude --version`으로 확인). (나) 경로로 진행한다. 팀원이 스킬 폴더를 복사해 쓰는 것도 안 되거나 모르면 (다)로 간다.
- `/team-weekly:weekly-actions`가 안 보이면 `skills/` 폴더가 `.claude-plugin/` **안**에 들어가 있지 않은지 본다. `skills/`는 꾸러미 폴더 바로 아래에 있어야 한다.
- 명령이나 출력이 여기 적힌 것과 다르면 버전이 다른 것이다. 공식 문서(code.claude.com/docs)의 플러그인 항목에서 현재 이름을 확인한다.
- 결과가 `test-run/`이 아닌 다른 곳에 생겼다면 Claude Code를 연 폴더가 다른 것이다. 스킬은 **연 폴더**를 기준으로 `inbox/`를 찾는다. README에 그 말을 적는다.

---
위 내용을 직접 실행해보세요.
실행이 끝나면 "완료" 또는 "다음"이라고 입력해주세요.

---

## QUIZ

**문제:** 스킬을 `team-weekly`라는 플러그인으로 묶었다. 팀원이 "`/weekly-actions`가 안 돼요"라고 한다. 가장 먼저 확인할 것은?

| 선택지 | 내용 |
|--------|------|
| A | 팀원의 컴퓨터 사양 |
| B | 플러그인으로 묶으면 명령에 꾸러미 이름이 붙는다는 것 — `/team-weekly:weekly-actions`로 실행했는지 |
| C | 스킬을 처음부터 다시 만들어야 하는지 |

**정답:** B — 플러그인 안의 스킬은 꾸러미 이름이 앞에 붙는다. 스킬은 그대로인데 부르는 이름이 바뀐 것이다. 이런 것이 README에 있어야 한다. A와 C는 원인을 보기 전에 건너뛴 것이다.

---

**적용 문제 (시나리오):** 플러그인 폴더를 zip으로 팀원 4명에게 보냈다. 2주 뒤 스킬의 규칙을 하나 고쳤다. 무엇을 해야 하나?

| 선택지 | 내용 |
|--------|------|
| A | 내 것만 고치면 된다. 팀원 것도 알아서 바뀐다 |
| B | `version`을 올리고 새 꾸러미를 다시 건네고, 결정 로그에 한 줄 남긴다. 최신본 위치는 인계 문서에 적어 둔다 |
| C | 팀원들에게 "각자 알아서 고치세요"라고 한다 |

**정답:** B — 폴더로 건넨 꾸러미는 받은 순간의 사본이다. 자동으로 바뀌지 않는다. 버전을 올려 무엇이 최신인지 가릴 수 있게 하고 다시 건넨다. A는 사본이라는 점을 놓쳤다. C는 네 사람이 네 가지 판을 쓰게 만든다.
