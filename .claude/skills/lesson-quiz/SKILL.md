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

| 입력 | 편 | 문제 파일 |
| ---- | ---- | ---- |
| `lv1` | Lv.1 — Claude Code를 시작하기 전에 | `references/quiz-lv1.md` |
| `lv2` | Lv.2 — Claude Code 확장 | `references/quiz-lv2.md` |
| `lv3` | Lv.3 — 업무 자동화 한 바퀴 | `references/quiz-lv3.md` |
| `lv4` | Lv.4 — 팀으로 넘기기 | `references/quiz-lv4.md` |
| `obsidian` | Obsidian — 두 번째 뇌 I | `references/quiz-obsidian.md` |
| `knowledge` | Knowledge — 두 번째 뇌 II | `references/quiz-knowledge.md` |

## 진행 규칙

1. 입력이 비었거나 표에 없으면 AskUserQuestion으로 편을 고르게 한다(단계 편 4개를 선택지로, 선택 분기 2개는 "기타"로 입력받는다).
2. 해당 문제 파일을 읽는다. **문제 파일에 있는 문항만 낸다.** 새 문항을 지어내지 않는다.
3. AskUserQuestion으로 낸다. 한 번에 최대 4문항이므로 Q1~Q3, Q4~Q5 두 번에 나눈다. 선택지 순서는 파일에 적힌 그대로 쓴다.
4. 두 번을 다 받은 뒤 한꺼번에 피드백한다. 문항마다 맞음/다시 보기, 정답, 한 줄 해설. 틀린 문항은 문제 파일의 **다시 볼 곳**을 그대로 옮긴다.
5. 결과를 `quiz-log.md`에 한 줄 덧붙인다: `- YYYY-MM-DD <편> — 다시 볼 곳: (목록 또는 "없음")`

## 결과 형식

```text
## <편> 복습 (YYYY-MM-DD)

| 문항 | 결과 | 다시 볼 곳 |
| ---- | ---- | ---- |
| Q1 | 맞음 | — |
| Q2 | 다시 보기 | Block 2 |

다음 할 일: (다시 볼 곳이 있으면 그 블록부터. 없으면 로드맵의 다음 편)
```

## 하지 않을 것

- "5문항 중 3개", 백분율, 등급을 말하지 않는다. 다시 볼 곳만 알려 준다
- 문제를 내기 전에 정답이나 해설을 보여 주지 않는다
- 문제 파일에 없는 사실로 해설을 늘리지 않는다
- 틀렸다고 같은 문항을 반복해서 묻지 않는다 — 그 편의 해당 블록으로 돌려보낸다
- 편을 듣지 않은 사람이 "미리 풀어 보겠다"고 하면 막지 않는다. 결과는 진단으로 쓰고, 틀린 블록부터 듣도록 안내한다
