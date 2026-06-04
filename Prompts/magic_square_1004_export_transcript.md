# MagicSquare_1004 — Export Transcript

> Cursor AI 교육 세션 전체 대화 Export  
> **기준일:** 2026-06-04  
> **세션 ID:** `0caf977a-26c4-4126-be17-8ceeb7ea8f7c`  
> **형식:** 사용자 프롬프트 → 실행 결과 (시간순)

---

## 목차

| # | 단계 | 주제 |
|---|------|------|
| 01 | 워크북 | Mom Test 워크북 템플릿 |
| 02 | STEP 1 | Mom Test 인터뷰 (역할극) |
| 03 | 저장 | Report · Prompts 파일 저장 |
| 04 | 질문 | Mom Test 질문 10개 (✅/❌) |
| 05 | 종료 | 인터뷰 종료 정리 |
| 06 | 업데이트 | Report · Prompts 갱신 |
| 07 | 세션 3 | 워크북 · R-G-I-O · 8계층 |
| 08 | 문서 | 문제 정의 Report · PRD |
| 09 | README | 프로젝트 README |
| 10 | GitHub | 원격 업로드 · PAT |
| 11 | Harness | ECB + Dual-Track TDD 골격 |
| 12 | Git | 전체 브랜치 푸시 |
| 13 | Rules | `.cursorrules` |
| 14 | Export | 본 Transcript · 세션 보고서 |

---

## 01. Mom Test 워크북 템플릿

### 프롬프트

```
## Mom Test 워크북 — MagicSquare_1004
### 페르소나:
### 인터뷰 답변 (과거 사실):
### 표면 문제 (금지 — 솔루션 섞인 문장):
### 진짜 문제 (한 문장):
```

### 실행 결과

- 워크스페이스 초기 상태(산출물 없음) 기준 **예시 워크북** 출력
- 이후 실제 인터뷰로 **대체·확정**

---

## 02. STEP 1 — Mom Test 인터뷰 (역할극)

### 프롬프트 (멘토 시작)

```
MagicSquare_1004 STEP 1 — Mom Test 인터뷰를 진행해.
너는 스타트업 멘토(Rob Fitzpatrick Mom Test 스타일)야.
나는 [페르소나: 4×4 부분 마방진을 손으로/코드로 다루는 학습자] 역할이야.
규칙: 한 번에 질문 1개, 솔루션 금지, 과거 사실·비용 중심
```

### 인터뷰 Q&A 요약

| # | 멘토 질문 (요지) | 학습자 답 |
|---|------------------|-----------|
| 1 | 최근 빈칸 2개 과제에서 무슨 일? | 대각선 1개 빼먹어 **20분** 낭비 |
| 2 | 20분 동안 한 행동? | **(A) 처음부터 격자 다시 채움** |
| 3 | 대각선 하나만 틀렸는데 왜 전체 재작업? | **오류 없이 전체 확인**하려고 |
| 4 | 전체 확인 방법? | **행 4 → 열 4 → 대각선 2** |
| 5 | 첫 시도 대각선 몇 개? | **2개 중 1개만** (3번) |
| 6 | 1개만 본 이유? | **깜빡** |
| 7 | 재발 방지? | **순서 기록** |
| 8 | 순서 기록 지속? | **또 썼음** (이후 과제에도) |
| 9 | 순서 기록 후 20분 낭비 재발? | **없어** |

### 확정 — 진짜 문제 (한 문장)

**4×4 마방진을 손으로 검증할 때 행·열까지는 맞춰도 대각선 같은 마지막 항목을 머릿속만으로는 빼먹기 쉽고, 한 번 놓치면 이미 맞춘 내용까지 못 믿어 전체를 처음부터 다시 들어가며(약 20분) 시간을 쓰게 된다.**

---

## 03. Report · Prompts 저장

### 프롬프트

```
보고서는 Report 에 저장해주고, 프롬프트는 Prompts 아래에 파일 하나로 저장해줘.
위 두 파일 저장해줘
```

### 실행 결과

| 파일 | 경로 |
|------|------|
| Mom Test 워크북 | `Report/1.mom_test_workbook_magic_square_1004.md` |
| Mom Test 프롬프트 | `Prompts/magic_square_1004_mom_test_prompts.md` |

---

## 04. Mom Test 질문 10개 (✅/❌)

### 프롬프트

```
MagicSquare_1004 Mom Test용 질문 10개를 만들어줘.
페르소나: 4×4 격자, 빈칸 2개(0), 1~16, 합 34 맞추는 학습자
각 질문에 ✅ Mom Test 준수 / ❌ 위반 표시
카테고리: 틀렸을 때 / 검증 비용 / 포기 / 재풀이 / 설명·공유
```

### 실행 결과

- 카테고리당 ✅ 1 + ❌ 1 = **10문항** 생성
- `Prompts/magic_square_1004_mom_test_prompts.md` **§06**에 반영 (report 업데이트 시)

---

## 05. 인터뷰 종료 정리

### 프롬프트

```
Mom Test 인터뷰 종료.
다음만 출력:
1. 표면 문제 (잘못된 정의)
2. 진짜 문제 (한 문장)
3. Mom Test 증거 3줄 (내 답에서 인용)
```

### 실행 결과

- 표면 문제 4종 (앱·자동검증·GUI·TDD) 분리
- 진짜 문제 · 증거 3줄 확정 → 워크북 §2에 반영

---

## 06. Report · Prompts 업데이트

### 프롬프트

```
report 와 prompt 를 업데이트 해줘
```

### 실행 결과

- 워크북: **인터뷰 종료** 상태, §2 종료 정리, 페르소나 상세화
- Prompts: §03 종료 정리, §06 질문 10개 추가
- “대 diagonal” → **“대각선”** 용어 통일

---

## 07. 세션 3 워크북

### 프롬프트

```
MagicSquare_1004 세션 3 워크북을 채워줘:
1) 주제 한 문장  2) R-G-I-O  3) 성공 기준 3개
4) 표면 문제 — 하지 않을 것
8계층: Rule, Command, (Skill), Test Loop
```

### 실행 결과 (요약)

| 항목 | 내용 |
|------|------|
| **주제** | 10줄 합 34 판정 + 실패 줄 특정 규칙 고정 |
| **Role** | 4×4 마방진 **검증자** |
| **Goal** | 10줄 MC=34 확인; 실패 줄 보고 |
| **SC-1~3** | 10줄 전부 / 줄 식별 / 순서 고정 |
| **Rule** | MC=34, 10줄, 행→열→대각선 |
| **Command** | `validate_lines`, `identify_failing_line` |
| **Test Loop** | RED(대각선 틀림) → GREEN → REFACTOR |

---

## 08. 문제 정의 Report · PRD

### 프롬프트

```
Report/01.MagicSquare_ProblemDefinition_Report.md와 docs/PRD.md를 위 초안으로 생성해줘.
```

### 실행 결과

| 파일 | 내용 |
|------|------|
| `Report/01.MagicSquare_ProblemDefinition_Report.md` | Executive Summary, Mom Test, R-G-I-O, INV, SC, 8계층, In/Out |
| `docs/PRD.md` | FR-01~08, SC-1~3, Gherkin, 오류 계약, 추적 매트릭스 |

---

## 09. README

### 프롬프트

```
@c:\DEV\MagicSquare_xx\ 참조해서 README.md 파일을 생성해줘
```

### 실행 결과

- `README.md`: 한 줄 요약, 진짜 문제, 도메인, v0.1, 문서 맵, 디렉터리, SC, 다음 단계

---

## 10. GitHub 업로드 · PAT

### 프롬프트

```
@https://github.com/rainbowblood-source/MagicSquare_xx.git 에 모든 파일을 업로드해줘.
3 에 대해 알려줘
PAT 를 넣고싶은데 프롬프트가 안떠
```

### 실행 결과

- `git init`, 초기 커밋 `1883fd6`, push **403** (`juvelop17` 권한 없음)
- **PAT 방법** 안내 (rainbowblood-source 계정, scope `repo`)
- **credential.helper=store** 캐시로 프롬프트 미표시 → `.git-credentials` 삭제 / `git credential reject` 안내

---

## 11. ECB + Dual-Track TDD Harness

### 프롬프트

```
MagicSquare_1004 ECB + Dual-Track TDD용 최소 Harness를 만들어줘.
- pyproject.toml (pytest만)
- src/boundary, src/control, src/entity (빈 __init__.py)
- tests/entity, tests/control, tests/boundary (빈 __init__.py)
코드·테스트 본문은 아직 작성하지 마. Harness 골격만.
```

### 실행 결과

```
MagicSquare_xx/
├── pyproject.toml
├── src/{entity,control,boundary}/__init__.py
└── tests/{entity,control,boundary}/__init__.py
```

- `pytest --collect-only` → **0 items** (정상)
- 커밋 `8414af3`

---

## 12. 전체 브랜치 푸시

### 프롬프트

```
깃헙에 모든 브랜치와 모든 작업 내용을 업로드해줘
```

### 실행 결과

- `.gitignore` 추가, `egg-info` 제외 → 커밋 `401a4eb`
- **`main`, `spec`, `staging`** 3브랜치 → `origin` 푸시 완료
- https://github.com/rainbowblood-source/MagicSquare_xx

---

## 13. `.cursorrules`

### 프롬프트

```
루트에 .cursorrules 초안을 새로 만들어줘.
도메인: 4×4, 빈칸 0×2, 1~16, MC=34, int[6] 1-index
오류 E001~E007 (boundary), entity E001~E005 처리 금지
ECB, Dual-Track, D-*/U-*, TDD 엄격, MagicConstant SSOT
40~80줄. 다른 파일은 만들지 마.
```

### 실행 결과

- `.cursorrules` **69줄** 생성 (로컬, 푸시 전 상태 가능)

---

## 14. 세션 보고서 · Export Transcript

### 프롬프트

```
보고서와 export transcript 작성해줘
```

### 실행 결과

| 파일 | 경로 |
|------|------|
| 세션 종합 보고서 | `Report/02.MagicSquare_Session_Report.md` |
| Export Transcript | `Prompts/magic_square_1004_export_transcript.md` (본 문서) |

---

## 부록 A — Mom Test 인터뷰 전체 답변 (과거 사실)

- 지난주 OO 과제, 빈칸 2개, 행·열 맞춤, **대각선 2개 중 1개만** 확인 → **약 20분** 낭비
- 틀린 뒤 **격자 처음부터 다시 채움** (“오류 없이 전체 확인”)
- 재작업: **행 4 → 열 4 → 대각선 2**
- 첫 시도: 두 번째 대각선 **깜빡**
- **순서 기록** → 이후 과제에도 사용
- 순서 기록 후 **20분급 낭비 재발 없음**

---

## 부록 B — 표면 문제 (금지 예시)

- ❌ “마방진 **앱/프로그램**이 있으면 좋겠어.”
- ❌ “**자동 검증** 기능이 필요해.”
- ❌ “**GUI**로 빈칸만 넣게 해주면 편해.”
- ❌ “**TDD/pytest** 하면 검증이 쉬울 거야.”

---

## 부록 C — 디렉터리 스냅샷 (세션 종료 시)

```
MagicSquare_xx/
├── .cursorrules
├── .gitignore
├── README.md
├── pyproject.toml
├── docs/PRD.md
├── Report/
│   ├── 01.MagicSquare_ProblemDefinition_Report.md
│   ├── 02.MagicSquare_Session_Report.md
│   └── 1.mom_test_workbook_magic_square_1004.md
├── Prompts/
│   ├── magic_square_1004_mom_test_prompts.md
│   └── magic_square_1004_export_transcript.md
├── src/{entity,control,boundary}/
└── tests/{entity,control,boundary}/
```

---

*End of Export Transcript — MagicSquare_1004*
