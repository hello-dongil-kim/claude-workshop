---
name: lesson-quiz
disable-model-invocation: true
argument-hint: "[lv1|lv2|lv3|lv4|obsidian|knowledge]"
compatibility: Claude Code project skill; designed for explicit slash command invocation.
description: |
  Claude Workshop 편별 복습 퀴즈. `/lesson-quiz <편>` 명령으로 시작한다.
  편을 마친 뒤 5문항으로 복습하고, 틀린 문항은 다시 볼 블록을 알려 준다. 점수는 매기지 않는다.
---

# 편별 복습 퀴즈

> **소요:** 편당 약 5분 | **문항:** 5개 | **결과:** 다시 볼 블록 목록

입력: `$ARGUMENTS`

## 편과 문제 파일

| 입력 | 편 | 문제 파일 | 다시 볼 때 여는 곳 |
| ---- | ---- | ---- | ---- |
| `lv1` | Lv.1 — Claude Code를 시작하기 전에 | `references/quiz-lv1.md` | [claude-workshop-lv1](https://github.com/hello-dongil-kim/claude-workshop-lv1) — `claude-workshop-lv1.md`를 Claude 앱에 첨부 |
| `lv2` | Lv.2 — Claude Code 확장 | `references/quiz-lv2.md` | [claude-workshop-lv2](https://github.com/hello-dongil-kim/claude-workshop-lv2) — `/session1-claude-md`, `/session2-skills` |
| `lv3` | Lv.3 — 업무 자동화 한 바퀴 | `references/quiz-lv3.md` | [claude-workshop-automation](https://github.com/hello-dongil-kim/claude-workshop-automation) — `/session-automation` |
| `lv4` | Lv.4 — 팀으로 넘기기 | `references/quiz-lv4.md` | [claude-workshop-team](https://github.com/hello-dongil-kim/claude-workshop-team) — `/session-team` |
| `obsidian` | Obsidian — 두 번째 뇌 I | `references/quiz-obsidian.md` | [claude-workshop-obsidian](https://github.com/hello-dongil-kim/claude-workshop-obsidian) — `/session-obsidian` |
| `knowledge` | Knowledge — 두 번째 뇌 II | `references/quiz-knowledge.md` | [claude-workshop-knowledge](https://github.com/hello-dongil-kim/claude-workshop-knowledge) — `/session-knowledge` |

## 진행 규칙

1. 입력이 비었거나 표에 없으면 AskUserQuestion으로 편을 고르게 한다(단계 편 4개를 선택지로. 선택 분기는 질문 문장에 "`obsidian`·`knowledge`는 직접 입력"이라고 적는다). 질문 도구를 쓸 수 없으면 편 코드 6개를 채팅에 보여 주고 하나를 입력받는다.
2. 해당 문제 파일을 읽는다. **문제 파일에 있는 문항만 낸다.** 새 문항을 지어내지 않는다.
3. AskUserQuestion으로 낸다. 한 번에 최대 4문항이므로 Q1~Q3, Q4~Q5 두 번에 나눈다. 선택지 순서는 파일에 적힌 그대로 쓴다. 질문 도구를 쓸 수 없으면 같은 문항과 선택지를 채팅에 적고 답을 기다린다(정답은 적지 않는다). 일부만 답하면 빠진 문항만 다시 묻는다.
4. 두 번을 다 받은 뒤 한꺼번에 피드백한다. 문항마다 맞음/다시 보기, 정답, 한 줄 해설. 틀린 문항은 문제 파일의 **다시 볼 곳**을 그대로 옮긴다.
5. 다섯 문항을 모두 답했을 때만 `quiz-log.md`에 한 줄 덧붙인다: `- YYYY-MM-DD <편> — 다시 볼 곳: (목록 또는 "없음")`

## 결과 형식

```text
## <편> 복습 (YYYY-MM-DD)

| 문항 | 결과 | 정답 · 해설 | 다시 볼 곳 |
| ---- | ---- | ---- | ---- |
| Q1 | 맞음 | A · (한 줄 해설) | — |
| Q2 | 다시 보기 | C · (한 줄 해설) | Block 2 |

다음 할 일: (다시 볼 곳이 있으면 위 표의 '여는 곳' — 레포 주소와 시작 명령 — 과 블록 번호.
없으면 다음 편: lv1 → Lv.2, lv2 → Lv.3, lv3 → Lv.4, lv4 → 리더 키트, obsidian → Knowledge, knowledge → 내 Vault에서 검색 한 번.
다음 편을 권할 때는 "그 편 README의 전제(앞 편의 산출물)를 먼저 확인하세요"를 한 줄 붙인다.
lv3은 퀴즈 결과와 상관없이 한 줄 더 붙인다: "내 업무로 혼자 해 보는 마무리 과제가 Lv.3에 있습니다. Lv.4는 과제를 마치지 않아도 시작할 수 있습니다")
```

## 하지 않을 것

- "5문항 중 3개", 백분율, 등급을 말하지 않는다. 다시 볼 곳만 알려 준다
- 문제를 내기 전에 정답이나 해설을 보여 주지 않는다
- 문제 파일에 없는 사실로 해설을 늘리지 않는다
- 틀렸다고 같은 문항을 반복해서 묻지 않는다 — 그 편의 해당 블록으로 돌려보낸다
- 편을 듣지 않은 사람이 "미리 풀어 보겠다"고 하면 막지 않는다. 결과는 진단으로 쓰고, 틀린 블록부터 듣도록 안내한다
