# 템플릿 색인

> 각 편에 든 양식을 "무엇을 하려는가"로 찾는다. 양식은 각 편의 레포에 있다 — 이 문서는 위치만 알려 준다.
> 경로는 각 레포의 루트 기준이다. Lv.2~Lv.4와 선택 분기의 양식은 `.claude/skills/<스킬 이름>/templates/` 아래에 있다.

## 하려는 일로 찾기

| 하려는 일 | 양식 | 편 |
| ---- | ---- | ---- |
| Claude에게 프로젝트 규칙을 알려 주고 싶다 | `claude-md-template.md` | Lv.2 S1 |
| 반복 작업을 한 줄 명령으로 만들고 싶다 | `skill-template.md` | Lv.2 S2 |
| 작업 뒤 자동으로 확인이 돌게 하고 싶다 | `hook-template.md` | Lv.2 S3 |
| 조사·분석을 따로 맡기고 싶다 | `subagent-template.md` | Lv.2 S4 |
| 만든 것을 묶어 배포하고 싶다 | `plugin-template.md` | Lv.2 WS |
| 자동화할 일이 맞는지 따지고 싶다 | `problem-statement.md` | Lv.3 B0 |
| 일을 단계로 쪼개고 사람 몫을 표시하고 싶다 | `step-table.md` | Lv.3 B1 |
| 결과가 맞는지 가려내는 기준을 만들고 싶다 | `check-criteria.md` | Lv.3 B2 |
| 검사와 승인 관문이 든 스킬을 만들고 싶다 | `weekly-actions-skill/SKILL.md` | Lv.3 B3 |
| 돌 때마다 기록을 남기고 싶다 | `run-log.md` | Lv.3 B5 |
| 예약 없이 정해진 때에 손으로 돌리고 싶다 | `manual-run-sheet.md` | Lv.3 B6 |
| 바꾼 것과 이유를 남기고 싶다 | `decision-log.md` | Lv.3 B7 |
| 배운 것을 내 업무에 혼자 옮겨 보고 싶다 | `capstone-record.md` (과제 문서는 `.claude/skills/session-automation/references/apply-guide.md`) | Lv.3 마무리 과제 |
| 자동화가 정말 이득인지 비교하고 싶다 | `before-after.md` | Lv.3 B3·B7 |
| 팀에 넘길 것을 고르고 싶다 | `asset-list.md` | Lv.4 B0 |
| 팀 공용 규칙 파일을 쓰고 싶다 | `team-claude-md.md` | Lv.4 B1 |
| 공용 폴더의 정본·민감 자료 규칙을 정하고 싶다 | `folder-rules.md` | Lv.4 B3 |
| 담당자와 중단 조건을 적어 두고 싶다 | `ownership.md` | Lv.4 B4 |
| 다른 사람이 문서만 보고 돌리게 하고 싶다 | `handover.md`, `acceptance-test.md` | Lv.4 B5 |
| Vault용 CLAUDE.md를 쓰고 싶다 | `claude-md-template.md` | Obsidian B3 |
| 노트·클리핑의 형식을 맞추고 싶다 | `note-template.md`, `clipping-template.md` | Obsidian B1·B4 |
| Vault의 지도와 운영 기록을 두고 싶다 | `index-template.md`, `log-template.md` | Obsidian B5 |
| 나만의 수집 스킬을 만들고 싶다 | `collector-skill-template.md` | Obsidian B7 |
| Vault를 의미로 검색하는 스킬을 두고 싶다 | `vault-search-skill/SKILL.md` | Knowledge B2 |
| 검색 규칙을 CLAUDE.md에 넣고 싶다 | `vault-claude-md-snippet.md` | Knowledge B5 |
| (심화) 벡터 검색을 붙이고 싶다 | `knowledge-search/`, `safety-cost-checklist.md` | Knowledge B8 |
| 팀의 AI 사용 원칙을 한 장으로 정하고 싶다 | [그라운드 룰](leader-kit/ground-rules.md) | 리더 키트 |
| 무엇을 잴지 정하고 싶다 | [지표 워크시트](leader-kit/metrics-worksheet.md) | 리더 키트 |
| 어떤 일을 어디까지 맡길지 정리하고 싶다 | [위임 목록](leader-kit/delegation-list.md) | 리더 키트 |
| 팀이 지금 무엇을 되풀이하고 피하는지 보고 싶다 | [20분 팀 점검](leader-kit/team-check-20min.md) | 리더 키트 |
| 회사에서 무엇을 쓸 수 있는지 확인하고 싶다 | [사전 확인표](enterprise/precheck.md) | 기업 과정 |

## 편별 목록

### Lv.1 — [claude-workshop-lv1](https://github.com/hello-dongil-kim/claude-workshop-lv1)

양식 파일은 따로 없다. `claude-workshop-lv1.md` 한 파일을 Claude 앱에 첨부해 진행한다. ODAF 프롬프트 공식과 마크다운 기초 문법이 본문에 들어 있다.

### Lv.2 — [claude-workshop-lv2](https://github.com/hello-dongil-kim/claude-workshop-lv2)

| 세션 | 양식 | 무엇 |
| ---- | ---- | ---- |
| S1 `session1-claude-md` | `claude-md-template.md` | 프로젝트 규칙 파일 |
| S2 `session2-skills` | `skill-template.md` | 스킬 1개의 뼈대 |
| S3 `session3-mcp-hooks` | `hook-template.md` | 훅 설정 |
| S4 `session4-agents` | `subagent-template.md` | 서브에이전트 정의 |
| WS `workshop-plugins` | `plugin-template.md` | 플러그인 구성 |

### Lv.3 — [claude-workshop-automation](https://github.com/hello-dongil-kim/claude-workshop-automation)

스킬 `session-automation`. 연습 데이터는 레포의 `samples/`에 있다.

| 블록 | 양식 | 무엇 |
| ---- | ---- | ---- |
| B0 | `problem-statement.md` | 한 문장 문제 정의 + 사다리(없애기 → 기존 기능 → AI 보조 → 자동화) |
| B1 | `step-table.md` | 단계표: 입력·판단·출력, 사람 몫, 걸린 시간 |
| B2 | `check-criteria.md` | 예/아니오 검사, 멈춤 규칙, 승인 지점 |
| B3 | `weekly-actions-skill/SKILL.md` | 검사와 승인 관문이 든 스킬 뼈대 |
| B5 | `run-log.md` | 실행 기록: 완료 / 완료·0건 / 멈춤 |
| B6 | `manual-run-sheet.md` | 수동 실행표 |
| B7 | `decision-log.md` | 결정 로그 (D1, D2…) |
| B3·B7 | `before-after.md` | 전후 비교표 — B3에서 실행·검토·수정 시간을 재서 적고, B7에서 최종 비교와 판정 + 접을 조건 |
| 마무리 과제 | `capstone-record.md` | 내 업무로 한 바퀴 돈 뒤 남기는 완료 기록 (숫자와 예/아니오만) |
| 전체 | `progress-template.md` | 진도 기록 |

완료 기록과 진도 기록을 뺀 여덟 가지는 자기 업무에 그대로 다시 쓴다. 마무리 과제의 규칙과 옮겨 쓸 때 바꿀 곳은 레포의 [`.claude/skills/session-automation/references/apply-guide.md`](https://github.com/hello-dongil-kim/claude-workshop-automation/blob/main/.claude/skills/session-automation/references/apply-guide.md)에 있다.

### Lv.4 — [claude-workshop-team](https://github.com/hello-dongil-kim/claude-workshop-team)

스킬 `session-team`. Lv.3 산출물이 없는 사람을 위한 시작 자산은 레포의 `samples/starter/`에 있다.

| 블록 | 양식 | 무엇 |
| ---- | ---- | ---- |
| B0 | `asset-list.md` | 넘길 자산 목록 |
| B1 | `team-claude-md.md` | 팀 규칙 파일 초안 |
| B3 | `folder-rules.md` | 공용 폴더 규칙: 정본, 민감 자료 분리 |
| B4 | `ownership.md` | 운영 책임표: 정·부 담당자, 유지 시간, 중단·폐기 조건 |
| B5 | `handover.md` | 인계 문서 |
| B5 | `acceptance-test.md` | 인수시험 기록 |
| B6 | `ground-rules.md` | (선택) 팀 그라운드 룰 초안 |
| 전체 | `progress-template.md` | 진도 기록 |

B2(플러그인으로 묶어 건네기)는 양식 없이 폴더를 직접 만든다.

### Obsidian — [claude-workshop-obsidian](https://github.com/hello-dongil-kim/claude-workshop-obsidian)

스킬 `session-obsidian`.

| 양식 | 무엇 |
| ---- | ---- |
| `claude-md-template.md` | Vault용 규칙서 + 지도 |
| `note-template.md` | 노트 한 장의 frontmatter와 본문 틀 |
| `clipping-template.md` | 웹 클리핑 원문 틀 |
| `index-template.md` | Vault 지도 |
| `log-template.md` | 운영 기록 |
| `collector-skill-template.md` | 수집 스킬 뼈대 |
| `sample-broken-note.md` | 점검 실습용으로 일부러 망가뜨린 노트 |
| `progress-template.md` | 진도 기록 |

### Knowledge — [claude-workshop-knowledge](https://github.com/hello-dongil-kim/claude-workshop-knowledge)

스킬 `session-knowledge`.

| 양식 | 무엇 |
| ---- | ---- |
| `vault-search-skill/SKILL.md` | 에이전트 검색 스킬 (추가 설치 없음) |
| `vault-claude-md-snippet.md` | CLAUDE.md에 넣는 검색 규칙 |
| `knowledge-search/` | (심화) 벡터 검색 엔진 한 벌 |
| `safety-cost-checklist.md` | (심화) 키·비용 점검표 |
| `progress-template.md` | 진도 기록 |

## 양식을 가져다 쓸 때

- **복사한 뒤 내 말로 고친다.** 양식을 채우지 않고 그대로 두면 Claude는 빈칸을 규칙으로 읽는다
- **예시 행은 지운다.** 예시가 남아 있으면 실제 내용과 섞인다
- **한 번에 하나만 들인다.** 양식 여덟 개를 한꺼번에 깔지 않는다. 필요해진 순서대로 더한다
