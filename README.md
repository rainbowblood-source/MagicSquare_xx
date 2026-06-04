# MagicSquare_1004

4×4 **부분 마방진** 도메인 — Mom Test 문제 정의부터 **10줄 검증 규칙** 고정까지 (Cursor AI 교육 · MagicSquare_1004)

| 항목 | 내용 |
|------|------|
| 상태 | **문서 단계** (v0.1) — 구현 코드 없음 |
| 기준일 | 2026-06-04 |
| 페르소나 | 4×4 격자, 빈칸 2개(`0`), 1~16, 합 **34** 맞추는 **학습자** |

---

## 한 줄 요약

Mom Test로 검증한 **진짜 문제**(손 검증 시 대각선 누락 → 전체 재작업·약 20분)를 바탕으로, **행·열·대각선 10줄**의 Magic Sum **34** 판정과 **실패 줄 식별** 규칙을 PRD·테스트로 고정하는 프로젝트이다. **v0.1은 솔버·GUI·앱이 아니다.**

---

## 진짜 문제 (Mom Test)

> 4×4 마방진을 손으로 검증할 때 행·열까지는 맞춰도 **대각선 같은 마지막 항목**을 머릿속만으로는 빼먹기 쉽고, 한 번 놓치면 이미 맞춘 내용까지 못 믿어 **전체를 처음부터 다시** 들어가며(**약 20분**) 시간을 쓴다.

**표면 문제(범위 아님):** “마방진 앱”, “자동 검증 기능”, “GUI”, “TDD가 목적” 등 — [`Report/1.mom_test_workbook_magic_square_1004.md`](Report/1.mom_test_workbook_magic_square_1004.md) 참고.

---

## 도메인 규칙 (요약)

| 규칙 | 내용 |
|------|------|
| 격자 | **4×4** |
| 빈칸 | `0`, **정확히 2개** |
| 값 | `0` 또는 **1~16**, `1~16` **중복 없음** |
| Magic Constant | **MC = 34** |
| 검사 대상 | **행 4 + 열 4 + 대각선 2 = 10줄** |
| 검사 순서 | 행 1→4 → 열 1→4 → 대각선 ↘ → ↙ |

---

## v0.1 범위

### In Scope

- 입력 스키마 검증 (4×4, 빈칸 2, 범위, 중복)
- **10줄** 합 34 판정 + **실패 줄** (`행i` / `열j` / `대각선↘` / `대각선↙`) 보고
- Rule · Command · (Skill) · **Test Loop** (RED → GREEN → REFACTOR) 정렬

### Out of Scope

- GUI / 웹 / CLI
- 빈칸 **솔버** (`int[6]` 완성)
- DB · 배포 · “마방진 앱”

상세: [`docs/PRD.md`](docs/PRD.md) §4

---

## 문서 맵

| 문서 | 역할 |
|------|------|
| [`docs/PRD.md`](docs/PRD.md) | **단일 출처** — FR·SC·INV·계약·Gherkin·추적 매트릭스 |
| [`Report/01.MagicSquare_ProblemDefinition_Report.md`](Report/01.MagicSquare_ProblemDefinition_Report.md) | 문제 정의 · Mom Test 근거 · 실패 조건 · 세션 3 8계층 |
| [`Report/1.mom_test_workbook_magic_square_1004.md`](Report/1.mom_test_workbook_magic_square_1004.md) | Mom Test 인터뷰 워크북 · 증거 3줄 |
| [`Prompts/magic_square_1004_mom_test_prompts.md`](Prompts/magic_square_1004_mom_test_prompts.md) | Mom Test 멘토·질문 10개(✅/❌) 프롬프트 |

**읽는 순서 (권장):** Mom Test 워크북 → 문제 정의 보고서 → PRD

---

## 디렉터리 구조

```
MagicSquare_xx/
├── README.md                 ← 이 파일
├── docs/
│   └── PRD.md                ← 요구사항 단일 출처
├── Report/
│   ├── 01.MagicSquare_ProblemDefinition_Report.md
│   └── 1.mom_test_workbook_magic_square_1004.md
└── Prompts/
    └── magic_square_1004_mom_test_prompts.md
```

---

## 성공 기준 (SC) — Mom Test 연결

| ID | 기준 |
|----|------|
| **SC-1** | **대각선 2개 포함** 10줄 **전부** 검사 |
| **SC-2** | 실패 시 **어느 줄**인지 반환 (전체 재작업 유발 방지) |
| **SC-3** | 검증 순서 **행→열→대각선** Rule/Test **고정** |

---

## 다음 단계 (구현 착수 시)

1. `docs/PRD.md` FR-01~08 기준 **RED** 테스트 작성 (`pytest`)
2. `validate_lines` / `identify_failing_line` **GREEN** 최소 구현
3. Mom Test 시나리오(대각선 1개 누락) **L3** 테스트로 재현
4. (이후 버전) 솔버 · Dual-Track UI — PRD §13

---

## 참고

- **교육 맥락:** Cursor AI를 활용한 소프트웨어 개발 과정 — Magic Square 토이 프로젝트
- **방법론:** Mom Test → 문제 정의 → Rule/Command/Test Loop → Dual-Track TDD (향후)
