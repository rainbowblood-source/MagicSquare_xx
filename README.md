# MagicSquare_1004

4×4 **부분 마방진** 도메인 — Mom Test 문제 정의부터 **10줄 검증 규칙** 고정까지 (Cursor AI 교육 · MagicSquare_1004)

| 항목 | 내용 |
|------|------|
| 상태 | **RED 단계** (v0.1) — `tests/` 작성 중 · `src/` 미구현 |
| RED 진행 | Logic **0/7** · Boundary **0/8** ([상세](docs/TDD_RED_TODO.md)) |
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
| [`docs/TDD_RED_TODO.md`](docs/TDD_RED_TODO.md) | Dual-Track **RED** 체크리스트 (Boundary `U-*` · Logic `D-*`) |
| [`Report/01.MagicSquare_ProblemDefinition_Report.md`](Report/01.MagicSquare_ProblemDefinition_Report.md) | 문제 정의 · Mom Test 근거 · 실패 조건 · 세션 3 8계층 |
| [`Report/02.MagicSquare_Session_Report.md`](Report/02.MagicSquare_Session_Report.md) | Mom Test ~ Harness 세션 종합 |
| [`Report/03.MagicSquare_TDD_D-LOC-01_Session_Report.md`](Report/03.MagicSquare_TDD_D-LOC-01_Session_Report.md) | TDD · D-LOC-01 RED/GREEN · pytest 환경 |
| [`Report/1.mom_test_workbook_magic_square_1004.md`](Report/1.mom_test_workbook_magic_square_1004.md) | Mom Test 인터뷰 워크북 · 증거 3줄 |
| [`Prompts/magic_square_1004_mom_test_prompts.md`](Prompts/magic_square_1004_mom_test_prompts.md) | Mom Test 멘토·질문 10개(✅/❌) 프롬프트 |
| [`Prompts/magic_square_1004_export_transcript.md`](Prompts/magic_square_1004_export_transcript.md) | 세션 1 Export Transcript |
| [`Prompts/magic_square_1004_export_transcript_tdd_loc01.md`](Prompts/magic_square_1004_export_transcript_tdd_loc01.md) | TDD·D-LOC-01 Export Transcript |

**읽는 순서 (권장):** Mom Test 워크북 → 문제 정의 보고서 → PRD

---

## 디렉터리 구조

```
MagicSquare_xx/
├── README.md                 ← 이 파일
├── docs/
│   ├── PRD.md                ← 요구사항 단일 출처
│   └── TDD_RED_TODO.md       ← RED 단계 To Do (U-* / D-*)
├── Report/
│   ├── 01.MagicSquare_ProblemDefinition_Report.md
│   ├── 02.MagicSquare_Session_Report.md
│   ├── 03.MagicSquare_TDD_D-LOC-01_Session_Report.md
│   └── 1.mom_test_workbook_magic_square_1004.md
└── Prompts/
    ├── magic_square_1004_mom_test_prompts.md
    ├── magic_square_1004_export_transcript.md
    └── magic_square_1004_export_transcript_tdd_loc01.md
```

---

## 성공 기준 (SC) — Mom Test 연결

| ID | 기준 |
|----|------|
| **SC-1** | **대각선 2개 포함** 10줄 **전부** 검사 |
| **SC-2** | 실패 시 **어느 줄**인지 반환 (전체 재작업 유발 방지) |
| **SC-3** | 검증 순서 **행→열→대각선** Rule/Test **고정** |

---

## TDD RED — 해야 할 목록

> **Phase:** RED (`tests/`만 변경 · `src/` 구현 금지)  
> **완료 기준:** `pytest -v --tb=short` → **FAIL** + 기대 실패 유형 일치  
> **상세·Given/Then:** [`docs/TDD_RED_TODO.md`](docs/TDD_RED_TODO.md)

**우선순위:** D-01, D-02 (Mom Test L3) → D-03~D-07 → U-IN → U-FLOW → U-OUT

### 사전 준비

- [ ] `pip install -e ".[dev]"`
- [ ] `tests/entity/`, `tests/control/`, `tests/boundary/` 준비
- [ ] 작업 선언: `Phase: RED · Layer: … · Track: Logic|UI · Test-ID: …`

### Logic Track (`D-*`) — `tests/entity/`, `tests/control/`

| | ID | 파일 | Expected RED |
|:-:|----|------|--------------|
| [ ] | **D-01** ★ | `tests/entity/test_d_validate_lines.py` | `ModuleNotFoundError` |
| [ ] | **D-02** ★ | `tests/entity/test_d_failing_line.py` | `AssertionError` |
| [ ] | **D-03** | `tests/entity/test_d_check_order.py` | `AssertionError` |
| [ ] | **D-04** | `tests/entity/test_d_magic_constant.py` | `AssertionError` |
| [ ] | **D-05** | `tests/entity/test_d_sum_line.py` | `ModuleNotFoundError` |
| [ ] | **D-06** | `tests/entity/test_d_enumerate_lines.py` | `ModuleNotFoundError` |
| [ ] | **D-07** | `tests/control/test_d_validate_usecase.py` | `ModuleNotFoundError` |

- [ ] **D-01** — 행·열=34, 대각선 ↙만 ≠34 → `ok=False`, `failing_line="대각선↙"` (FR-05, SC-1)
- [ ] **D-02** — 행2만 ≠34 → `failing_line="행2"` (FR-07, SC-2)
- [ ] **D-03** — 검사 순서 행→열→대각선, 첫 실패 줄 (FR-08, SC-3)
- [ ] **D-04** — 10줄 모두 34 → `ok=True` (FR-06)
- [ ] **D-05** — `sum_line(cells)` (Skill)
- [ ] **D-06** — `enumerate_check_lines` → 10 `LineSpec` (Skill)
- [ ] **D-07** — control 유스케이스 → D-01과 동일 `ValidationResult`

```bash
pytest tests/entity/test_d_validate_lines.py -v --tb=short
pytest tests/entity tests/control -v --tb=short
```

### Boundary Track (`U-*`) — `tests/boundary/`

| | ID | 파일 | Expected RED |
|:-:|----|------|--------------|
| [ ] | **U-IN-01** | `tests/boundary/test_u_grid_input.py` | `ModuleNotFoundError` |
| [ ] | **U-IN-02** | ↑ | `AssertionError` |
| [ ] | **U-IN-03** | ↑ | `AssertionError` |
| [ ] | **U-IN-04** | ↑ | `AssertionError` |
| [ ] | **U-IN-05** | ↑ | `AssertionError` |
| [ ] | **U-FLOW-01** | `tests/boundary/test_u_flow.py` | `pytest.fail()` RED |
| [ ] | **U-FLOW-02** | ↑ | `pytest.fail()` RED |
| [ ] | **U-OUT-01** | `tests/boundary/test_u_result_contract.py` | `pytest.fail()` RED |

- [ ] **U-IN-01** — `grid=None` → **E003**
- [ ] **U-IN-02** — `grid=3×4` → **E001**
- [ ] **U-IN-03** — 빈칸 0개(≠2) → **E002**
- [ ] **U-IN-04** — 값 17 등 → **E003**
- [ ] **U-IN-05** — `1~16` 중복 → **E004**
- [ ] **U-FLOW-01** — 크기 위반 시 `validate_lines` **0회**
- [ ] **U-FLOW-02** — `grid=None` 시 usecase **0회**
- [ ] **U-OUT-01** — G1 유효 입력 → `ok=True`, `failing_line=None`

```bash
pytest tests/boundary/test_u_grid_input.py -v --tb=short
pytest tests/boundary/ -v --tb=short
```

### RED 공통 (Test-ID 1건당)

- [ ] docstring에 Test-ID · FR · SC 기록
- [ ] AAA 테스트 작성 후 `pytest` **FAIL** 확인
- [ ] **Expected RED** 유형 일치 · **`src/` 미변경**

### RED 금지 · Track 완료

- [ ] `skip` / `xfail` / assert 완화 없음
- [ ] Logic 테스트에서 boundary import·`@patch` 우회 없음
- [ ] Mom Test 표면 문제(앱·GUI·솔버) FR 추가 없음
- [ ] Logic Track RED: `pytest tests/entity tests/control` → FAIL
- [ ] Boundary Track RED: `pytest tests/boundary` → FAIL

### RED 완료 후 (GREEN)

- [ ] D-01 GREEN — `validate_lines` 최소 구현
- [ ] D-02~D-07 · U-* 순차 GREEN
- [ ] REFACTOR — `LineSpec`, `constants.py`, `pytest -ra` 전체 green
- [ ] (이후) 솔버 · Dual-Track UI — PRD §13

---

## 참고

- **교육 맥락:** Cursor AI를 활용한 소프트웨어 개발 과정 — Magic Square 토이 프로젝트
- **방법론:** Mom Test → 문제 정의 → Rule/Command/Test Loop → Dual-Track TDD (향후)
