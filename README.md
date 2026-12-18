# Claude Workshop — 로드맵

> **대상:** 비개발 실무자(기획·디자인·마케팅·운영)와 그 팀의 리더
> **형식:** 편마다 레포 하나. 폴더를 열고 슬래시 명령 하나를 입력하면 튜터가 설명 → 실습 → 퀴즈 순으로 진행한다 (Lv.1만 Claude 대화에 교재 파일을 첨부한다)
> **Claude를 처음 쓴다면:** [Lv.1 README의 "처음이라면"](https://github.com/hello-dongil-kim/claude-workshop-lv1#처음이라면--여기서부터)부터 시작한다. 진단은 건너뛴다
> **이 레포의 역할:** 어디서 시작할지 정하고(진단), 편을 고르고, 끝낸 편을 복습한다. 수업 내용은 각 편의 레포에 있다

기능을 쓰는 법에서 끝나지 않는다. 내 작업 환경을 갖추고, 반복 업무 하나를 끝까지 자동화해 돌려 보고, 그것을 팀이 쓰는 표준으로 넘기는 데까지 간다.

---

## 한 장 로드맵

| 단계 | 끝났을 때 손에 남는 것 | 편 | 소요 | 선행 |
| ---- | ---- | ---- | ---- | ---- |
| **0. 진단** (선택) | 내 시작 편 | 이 레포 — `/self-assessment` | 약 5분 | Claude Code가 설치돼 있어야 한다. 처음이면 건너뛰고 Lv.1부터 |
| **1. 개인 환경** | Claude Code 설치, 첫 대화 | [Lv.1 — Claude Code를 시작하기 전에](https://github.com/hello-dongil-kim/claude-workshop-lv1) | 약 100분 | 없음. Claude를 처음 써도 된다. Part 1~7은 무료 계정으로 시작할 수 있다. Part 9의 로그인부터는 Claude Code가 포함된 구독이나 쓴 만큼 요금을 내는 Claude Console 계정이 필요하다 |
| | CLAUDE.md, 스킬 1개 | [Lv.2 — Claude Code 확장](https://github.com/hello-dongil-kim/claude-workshop-lv2) | 필수 약 81분 (S1·S2) + 선택 약 90분 (S3·S4·WS) | Lv.1 |
| **2. 업무 자동화 1개** | 연습 업무로 도는 자동화(예약 또는 수동 실행표) + 실행 기록 + 전후 비교. 그 뒤 내 업무로 혼자 해 보는 마무리 과제(시간 밖) | [Lv.3 — 업무 자동화 한 바퀴](https://github.com/hello-dongil-kim/claude-workshop-automation) | 약 165분 + 선택 15분 | Lv.2 |
| **3. 팀 표준** | 팀 규칙 초안, 배포 꾸러미(플러그인 또는 공용 폴더용), 인계 문서와 인수시험 기록 | [Lv.4 — 팀으로 넘기기](https://github.com/hello-dongil-kim/claude-workshop-team) | 약 110분 + 선택 15분 | Lv.3의 연습 산출물 (없으면 Lv.4에 든 시작 자산). 마무리 과제는 선행 조건이 아니다 |

**선택 분기** — 고른 업무가 쌓인 자료를 읽거나 찾아야 할 때 듣는다. Obsidian은 Lv.2 뒤라면 언제든 된다. Knowledge는 **운영 중인 Vault**가 있어야 하고, Obsidian의 선택 블록 B7(나만의 수집 스킬)까지 했거나 스킬을 직접 만들어 본 사람이 전제다.

| 편 | 끝났을 때 손에 남는 것 | 소요 |
| ---- | ---- | ---- |
| [Obsidian — 두 번째 뇌 I](https://github.com/hello-dongil-kim/claude-workshop-obsidian) | Claude가 읽는 Vault와 운영 루프 | 약 82분 + 선택 25분 |
| [Knowledge — 두 번째 뇌 II](https://github.com/hello-dongil-kim/claude-workshop-knowledge) | 의미 검색과 주제 지도 | 기본 약 70분 + 선택 약 25분 + 심화 약 30분 |

```text
Lv.1 → Lv.2 → Lv.3 → Lv.4          (Claude Code를 이미 쓰면 진단으로 시작 편을 고른다)
          └→ (선택) Obsidian → Knowledge
```

> 소요 시간은 편을 설계할 때 잡은 추정값이다. 실제로 재 본 값이 아니다. 한 번에 끝낼 필요는 없다 — Lv.2부터는 편마다 `progress.md`에 진도가 남아 이어서 할 수 있다. Lv.1은 Claude 앱에서 진행해 파일로 남지 않으므로, 끝낸 파트를 직접 적어 두고 다음에 알려 준다.

---

## 어디서 시작하나

| 지금 나는 | 시작 편 |
| ---- | ---- |
| Claude를 처음 쓴다. 또는 앱만 써 봤고 Claude Code는 설치하지 않았다 | Lv.1 |
| Claude Code로 대화는 해 봤다. CLAUDE.md나 스킬은 안 만들어 봤다 | Lv.2 |
| CLAUDE.md와 스킬을 만들어 쓴다. 정해진 때에 도는 것이 없거나, 있어도 실행 기록이나 검사 기준이 없다 | Lv.3 |
| 정해진 때에 도는 자동화(예약이든 수동 실행표든)에 실행 기록과 검사 기준이 있다. 팀은 아직 못 쓴다 | Lv.4 |
| 자료가 많이 쌓여 있고 찾기가 어렵다 | Obsidian → Knowledge (Lv.2 뒤) |

확실하지 않으면 이 폴더를 Claude Code로 열고 `/self-assessment`를 입력한다. 최대 10문항에 답하면 시작 편을 추천한다.

---

## 사용 방법

**Claude Code를 아직 설치하지 않았다면** 진단을 건너뛴다. 시작 편은 Lv.1이다 — Lv.1 레포의 `claude-workshop-lv1.md`를 Claude 앱에 첨부해 시작한다. 아래는 Claude Code가 설치된 사람의 순서다.

| 단계 | 할 일 |
| ---- | ---- |
| **1** | 이 레포를 내려받아 폴더를 Claude Code로 연다 (데스크톱 앱 Code 탭, IDE 확장, 터미널 중 하나) |
| **2** | `/self-assessment` — 시작 편을 추천받는다 |
| **3** | 추천받은 편의 레포를 내려받아 그 폴더를 열고, 그 편의 슬래시 명령으로 시작한다 (Lv.1만 파일을 Claude 앱에 첨부한다). 리더 키트를 추천받았으면 이 레포의 [위임 목록](leader-kit/delegation-list.md)을 연다 |
| **4** | 편을 마치면 이 폴더로 돌아와 `/lesson-quiz lv2`처럼 입력해 복습한다 |

| 명령 | 하는 일 |
| ---- | ---- |
| `/self-assessment` | 10문항 진단. 시작 편과 건너뛰어도 되는 편을 알려 준다 |
| `/lesson-quiz <편>` | 편별 복습 퀴즈 5문항. `<편>`은 `lv1` `lv2` `lv3` `lv4` `obsidian` `knowledge` 중 하나. 틀린 문항은 다시 볼 블록을 알려 준다 |

점수·등수·수료 기준은 없다. 퀴즈는 어디를 다시 볼지 알려 주는 용도다.

### 편별 시작 명령

| 편 | 시작 |
| ---- | ---- |
| Lv.1 | `claude-workshop-lv1.md` 파일을 Claude 앱에 첨부하고 "실행해줘" |
| Lv.2 필수 | `/session1-claude-md` → `/session2-skills` (여기까지 하면 Lv.3으로 갈 수 있다) |
| Lv.2 선택 | `/session3-mcp-hooks`, `/session4-agents`, `/workshop-plugins` |
| Lv.3 | `/session-automation` |
| Lv.4 | `/session-team` |
| Obsidian | `/session-obsidian` |
| Knowledge | `/session-knowledge` |

---

## 이 과정이 다루는 것과 다루지 않는 것

| 다룬다 | 다루지 않는다 |
| ---- | ---- |
| 반복 업무를 골라 끝까지 자동화하고 돌려 보는 한 바퀴 | 기능 전체 목록 — [공식 문서](https://code.claude.com/docs)를 본다 |
| 만든 뒤의 일: 실행 기록, 고장과 복구, 결정 기록, 접을 조건 | 개발자용 예제(코드 리뷰, 배포) |
| "다 했어요" 대신 검사 결과로 확인하는 습관, 사람이 승인하는 관문 | 프롬프트 요령 모음 |
| 개인 자산을 팀 자산으로 넘기는 일 | 특정 회사 도구의 관리자 설정 |

과정 전체에 깔린 원칙은 다섯 가지다.

1. **기능이 아니라 행동.** 블록마다 남는 것은 파일이나 기록 1개다
2. **사람이 먼저 한다.** 맡길 일은 손으로 한 번 해 보고, AI 결과를 그것과 대조한다
3. **안전장치가 먼저, 연결은 나중.** 검사 기준과 승인 지점을 정한 뒤에 만든다
4. **실행 기록을 매번 남긴다.** 돌지 않은 날은 기록이 있어야 보인다
5. **멈추는 것도 성과다.** 이득이 없으면 접는다. 접을 조건을 미리 적는다

---

## 기업·팀으로 들을 때

같은 레포를 예습 교재로 쓰고, 라이브 6회에서 팀 업무에 적용한다. 리더 세션 3회가 따로 있다.

| 회 | 주제 | 예습 (산출물 1개) | 끝났을 때 |
| ---- | ---- | ---- | ---- |
| 1 | 도구 감각과 시작 기준선 | 진단 결과 | 개인 기준선 + 반복 업무 후보 |
| 2 | 내 작업 환경 | 내 CLAUDE.md (Lv.2 S1) | CLAUDE.md + 스킬 1개 |
| 3 | 문제 정의와 타당성 | 연습 업무의 단계표 (Lv.3 B0~B1) | 팀 업무 1개의 문제 정의 + 기준선 |
| 4 | 기준 먼저, 조립, 시험 예약 | 검사 기준과 스킬 (Lv.3 B2~B3). 현장에서 B4 읽기 연결 → B5 고장·복구 → B6 시험 예약 순으로 잇는다 | 연습 예약은 꺼 둔 상태. 팀 업무용은 검사 기준과 승인 지점을 쓰고, 허용된 사본으로 정상·멈춤·복구를 한 번씩 확인한 뒤에 시험 예약을 켠 상태. 수동 경로는 담당자와 첫 실행 시각을 정한 상태 |
| 5 | 기록 읽기와 고치기 | 1주 실행 기록 (중간 점검용) | 계속할지 접을지의 결정 |
| 6 | 팀으로 넘기기 | 인계 문서 초안 (Lv.4 B0~B4 + B5의 문서 작성까지. 인수시험은 현장에서) | 인수시험 기록이 붙은 팀 표준. 만든 사람이 아닌 팀원이 문서만 보고 통과해야 인수 완료다. 배포 보류로 합의한 팀은 약식 문서 점검까지 하고 `정식 인수 보류`로 기록한다 |

| 리더 세션 | 시점 | 정하는 것 |
| ---- | ---- | ---- |
| ① | 1회 전 | 과정 목표, 사전 확인표, 넣어도 되는 데이터, 학습 시간, 업무 후보 |
| ② | 3회 전 | 업무 선정 기준, 무엇을 잴지, 그라운드 룰 초안 |
| ③ | 5회 전 | 운영 책임자, 승인이 필요한 결과물, 중단 기준 |

- **시작 전에 [사전 확인표](enterprise/precheck.md)를 채운다.** 승인된 도구·데이터·설치·연결 범위에 따라 진행 방식이 정해진다
- **외부 연결이나 예약 실행이 막힌 조직은 수동 실행형으로 진행한다.** 폴더 입출력과 수동 실행표로 같은 과정을 끝낼 수 있다
- **Claude Code 자체를 쓸 수 없는 조직은 이 과정의 대상이 아니다**
- 리더가 쓰는 문서 4종은 [리더 키트](leader-kit/)에 있다: [그라운드 룰](leader-kit/ground-rules.md) · [지표 워크시트](leader-kit/metrics-worksheet.md) · [위임 목록](leader-kit/delegation-list.md) · [20분 팀 점검](leader-kit/team-check-20min.md)

---

## 템플릿 색인

각 편에 든 양식(CLAUDE.md, 스킬, 훅, 플러그인, 검사 기준, 실행 기록, 인계 문서…)을 한곳에서 찾으려면 [CATALOG.md](CATALOG.md)를 본다.

## 파일 구조

```text
claude-workshop/
├── README.md                  ← 로드맵 (이 문서)
├── CATALOG.md                 ← 편별 템플릿 색인
├── enterprise/
│   └── precheck.md            ← 기업용 사전 확인표
├── leader-kit/                ← 리더 문서 4종
│   ├── ground-rules.md
│   ├── metrics-worksheet.md
│   ├── delegation-list.md
│   └── team-check-20min.md
├── scripts/
│   └── check_hub.py           ← 구조 검사
└── .claude/skills/
    ├── self-assessment/       ← /self-assessment
    └── lesson-quiz/           ← /lesson-quiz <편>
        └── references/        ← 편별 문제 6종
```

## 문제 해결

| 증상 | 확인할 것 |
| ---- | ---- |
| `/self-assessment`가 목록에 없다 | 이 레포의 **폴더**를 열었는지 (파일 하나가 아니라). 연 뒤 새 대화를 시작한다 |
| `/lesson-quiz`가 편을 묻는다 | 뒤에 편 이름을 붙이지 않았다. 묻는 대로 고르면 된다 |
| 진단 결과가 실제와 다르다 | 진단은 추천이다. "어디서 시작하나" 표를 보고 직접 고른다 |
| 편의 화면·메뉴 이름이 교재와 다르다 | Claude Code는 자주 바뀐다. [공식 문서](https://code.claude.com/docs)에서 현재 이름을 확인한다 |

---

## 만든 사람

**김동일 (Dongil Kim)**

- Email: <hello@dongil.kim>
- LinkedIn: <https://www.linkedin.com/in/hellodongilkim/>
- GitHub: <https://github.com/hello-dongil-kim/>
