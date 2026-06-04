# TDD RED To Do List — MagicSquare_1004

| 항목 | 내용 |
|------|------|
| 문서 버전 | 0.1 |
| 기준일 | 2026-06-04 |
| Phase | **RED** (구현 금지 — `tests/`만 변경) |
| 단일 출처 | [`PRD.md`](PRD.md) · [`.cursor/skills/magic-square-tdd/reference.md`](../.cursor/skills/magic-square-tdd/reference.md) · [`.cursorrules`](../.cursorrules) |

> **상태:** 문서·하네스 단계 — 아래 항목은 RED 테스트 **작성·실패 확인** 체크리스트이다.  
> **완료 기준:** 해당 파일 `pytest -v --tb=short` → 기대 실패 유형 확인 (`ModuleNotFoundError` / `AssertionError` / `pytest.fail()` RED).

---

## 우선순위

1. **Logic (Mom Test L3)** — D-01, D-02
2. **Logic (나머지 entity/control)** — D-03 ~ D-07
3. **Boundary (UI Track)** — U-IN → U-FLOW → U-OUT

---

## Track B — Boundary RED (`tests/boundary/`)

**Layer:** `boundary` · **Track:** UI · **파일명:** `test_u_*.py` · **Mock:** Control/Entity 주입 허용  
**금지:** 10줄 합·MC 판정을 boundary 테스트에 중복 구현

### 입력 검증 (U-IN)

- [ ] **U-IN-01** — `tests/boundary/test_u_grid_input.py` (또는 동등 파일)
  - **Given:** `grid=None`
  - **Then:** **E003** (`E_RANGE` — null·타입 거부)
  - **Expected RED:** `ModuleNotFoundError`
  - **FR:** FR-03 · **INV:** —

- [ ] **U-IN-02**
  - **Given:** `grid=3×4` (행·열 크기 위반)
  - **Then:** **E001** (`E_SIZE` — `Grid must be 4 by 4.`)
  - **Expected RED:** `AssertionError`
  - **FR:** FR-01 · **INV:** INV-01

- [ ] **U-IN-03**
  - **Given:** `0` 빈칸 **0개** (또는 ≠2)
  - **Then:** **E002** (`E_EMPTY_COUNT`)
  - **Expected RED:** `AssertionError`
  - **FR:** FR-02 · **INV:** INV-03 · **Gherkin:** PRD §9.3 L3

- [ ] **U-IN-04**
  - **Given:** 셀 값 **17** 등 `0`·`1~16` 외
  - **Then:** **E003** (`E_RANGE`)
  - **Expected RED:** `AssertionError`
  - **FR:** FR-03 · **INV:** INV-04

- [ ] **U-IN-05**
  - **Given:** `1~16` **중복** (예: 두 칸에 `7`)
  - **Then:** **E004** (`E_DUPLICATE`)
  - **Expected RED:** `AssertionError`
  - **FR:** FR-04 · **INV:** INV-04

### 흐름 · 호출 차단 (U-FLOW)

- [ ] **U-FLOW-01** — `tests/boundary/test_u_flow.py`
  - **Given:** U-IN-02와 동일 (3×4 크기 위반)
  - **Then:** `control.validate_lines` **0회**; 10줄 검사 **미수행**
  - **Expected RED:** `pytest.fail()` RED
  - **FR:** FR-01 · **연결:** PRD §9.3 (입력 거부 시 도메인 미호출)

- [ ] **U-FLOW-02**
  - **Given:** `grid=None`
  - **Then:** usecase / `execute()` **0회** 호출
  - **Expected RED:** `pytest.fail()` RED
  - **FR:** FR-03

### 출력 · 계약 (U-OUT)

- [ ] **U-OUT-01** — `tests/boundary/test_u_result_contract.py`
  - **Given:** 유효 4×4·빈칸 2·범위·중복 OK (**G1** fixture — PRD §9.1 L1)
  - **Then:** `ValidationResult`: `ok is True`, `failing_line is None`
  - **Expected RED:** `pytest.fail()` RED
  - **FR:** FR-01~04 통과 후 계약 · **Note:** v0.1 Out of Scope — `int[6]` / `len(result)==6` 미포함

**G1 정의:** 4×4, `0` 정확히 2개, 값 `0` 또는 `1~16`, `1~16` 중복 없음.

### Boundary RED 실행 (참고)

```bash
pytest tests/boundary/test_u_grid_input.py -v --tb=short
pytest tests/boundary/ -v --tb=short
```

---

## Track A — Logic RED (`tests/entity/`, `tests/control/`)

**Layer:** `entity` / `control` · **Track:** Logic · **파일명:** `test_d_*.py`  
**금지:** `src/boundary` import · Logic Track `@patch` Domain Mock

### Entity — Mom Test 우선

- [ ] **D-01** — `tests/entity/test_d_validate_lines.py`
  - **Given:** 행·열 합=34, **대각선 ↙만** ≠34 (Mom Test L3)
  - **Then:** `validate_lines` → `ok=False`, `failing_line="대각선↙"`
  - **Expected RED:** `ModuleNotFoundError`
  - **FR:** FR-05 · **SC:** SC-1 · **PRD:** §8.4 Test Loop · T-D-01

- [ ] **D-02** — `tests/entity/test_d_failing_line.py`
  - **Given:** **행2만** 합≠34, 나머지 줄 OK
  - **Then:** `failing_line="행2"` (`identify_failing_line` 동일 계약)
  - **Expected RED:** `AssertionError`
  - **FR:** FR-07 · **SC:** SC-2 · **PRD:** Test Loop “특정 행만 합≠34” · T-D-02

### Entity — 순서 · 통과 · Skill

- [ ] **D-03** — `tests/entity/test_d_check_order.py`
  - **Given:** 여러 줄이 틀릴 수 있는 격자
  - **Then:** 검사 순서 **행4→열4→대각선2**; 첫 실패 = 순서상 가장 이른 줄
  - **Expected RED:** `AssertionError`
  - **FR:** FR-08 · **SC:** SC-3 · **T-D-03**

- [ ] **D-04** — `tests/entity/test_d_magic_constant.py`
  - **Given:** 10줄 **모두** 합=34 (완성 격자)
  - **Then:** `ok=True`, `failing_line=None`
  - **Expected RED:** `AssertionError`
  - **FR:** FR-06 · **INV:** INV-02 · **T-D-04**

- [ ] **D-05** — `tests/entity/test_d_sum_line.py`
  - **Given:** 한 줄 `cells` fixture
  - **Then:** `sum_line(cells)` == 기대 합
  - **Expected RED:** `ModuleNotFoundError`
  - **FR:** Skill (`PRD` §8.3)

- [ ] **D-06** — `tests/entity/test_d_enumerate_lines.py`
  - **Given:** 유효 4×4 grid
  - **Then:** `enumerate_check_lines` → **10**개 `LineSpec`, 순서 행→열→↘→↙
  - **Expected RED:** `ModuleNotFoundError`
  - **FR:** Skill · **INV:** INV-05, INV-06

### Control

- [ ] **D-07** — `tests/control/test_d_validate_usecase.py`
  - **Given:** D-01과 동일 격자 (boundary **통과** 입력 가정)
  - **Then:** control 유스케이스 → entity 조합 후 **동일** `ValidationResult`
  - **Expected RED:** `ModuleNotFoundError`
  - **FR:** Control layer · **reference:** D-07

### Logic RED 실행 (참고)

```bash
pytest tests/entity/test_d_validate_lines.py -v --tb=short
pytest tests/entity tests/control -v --tb=short
```

---

## Boundary vs Logic 역할 (참고)

| 구분 | Boundary (`U-*`) | Logic (`D-*`) |
|------|------------------|---------------|
| 검증 대상 | 4×4·빈칸2·범위·중복·호출 차단·결과 형식 | 10줄 합 34, 줄 식별, 검사 순서 |
| 오류 | **E001~E005** throw (`boundary` 전담) | `ValidationResult` / `FailingLine` (E006은 boundary 매핑) |
| RED 1차 실패 | import 없음 → `ModuleNotFoundError` | `ModuleNotFoundError` 또는 `AssertionError` |

```
boundary (U-*)  →  입력·흐름·계약
control  (D-07) →  entity 조립
entity   (D-*)  →  10줄 MC=34 판정
```

---

## RED 단계 금지 (체크)

- [ ] RED 사이클 중 **`src/` 미변경** 유지
- [ ] `@pytest.mark.skip` / `xfail` / assert 완화 **사용 안 함**
- [ ] Logic 테스트에서 `@patch` boundary·entity 우회 **사용 안 함**
- [ ] Mom Test **표면 문제**(앱·GUI·솔버) FR 추가 **안 함**

---

## 완료 후 다음 단계 (GREEN — 본 문서 범위 아님)

1. D-01 GREEN — `src/entity/` `validate_lines` 최소 구현
2. D-02 ~ 순차 GREEN
3. Boundary U-* GREEN — `src/boundary/` E001~E005
4. REFACTOR — `LineSpec`, `constants.py` (MC=34 SSOT), `pytest -ra` 전체 green

---

## 개정 이력

| 버전 | 일자 | 변경 |
|------|------|------|
| 0.1 | 2026-06-04 | Dual-Track RED 설계표 → To Do checklist 초안 |
