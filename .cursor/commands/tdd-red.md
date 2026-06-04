# TDD RED — 실패 테스트 먼저

MagicSquare_1004 · Dual-Track TDD · **RED 단계만** (구현 금지)

단일 출처: `docs/PRD.md`, `.cursorrules` · D-* ID: `.cursor/skills/magic-square-tdd/reference.md`

---

## 필수 선언

**응답 첫 줄** (그대로 출력):

```
Phase: red | Layer: entity|control|boundary | Track: Logic|UI | Test-ID: D-xx|U-xx
```

| Track | Layer | 테스트 경로 | 파일명 |
|-------|-------|-------------|--------|
| Logic | entity, control | `tests/entity/`, `tests/control/` | `test_d_*.py` |
| UI | boundary | `tests/boundary/` | `test_u_*.py` |

---

## 절차

1. **ID 확인** — PRD FR·SC·INV와 [reference.md](../skills/magic-square-tdd/reference.md)에서 `D-*` 또는 `U-*` 확정; docstring/주석에 Test-ID 기록.
2. **Track 분기**
   - **Logic:** 10줄 검증·순서·줄 식별 (FR-05~08). `src/boundary` import **금지**.
   - **UI:** E001~E005 입출력·계약 (FR-01~04). 비즈니스 규칙(10줄 합) **테스트에 넣지 않음**.
3. **AAA 테스트 작성** — Arrange(격자 fixture) · Act(호출) · Assert(기대 결과). Mom Test L3 우선: 행·열 OK, **대각선 1개 틀림** → Fail + 줄 지목.
4. **import** — Logic: `from entity...` / `from control...` 만. UI: boundary 대상; Control/Entity **Mock 허용**.
5. **pytest 실행** — 아래 bash 예시; **FAIL** 확인 (ImportError / AssertionError / ModuleNotFoundError).
6. **보고** — 아래 보고 항목 출력. **`src/` 미변경** 확인.

---

## pytest 예시 (bash)

```bash
cd c:/DEV/MagicSquare_xx
pip install -e ".[dev]"

# Logic — entity RED (단일 파일)
pytest tests/entity/test_d_validate_lines.py -v --tb=short

# Logic — control RED
pytest tests/control/test_d_validate_usecase.py -v --tb=short

# Logic — Track 전체 (신규 RED 포함 시 FAIL 기대)
pytest tests/entity tests/control -v --tb=short

# UI — boundary RED
pytest tests/boundary/test_u_grid_size.py -v --tb=short
```

**기대:** `1 failed` 또는 `ERROR` (구현 없음). **기대 아님:** `passed` (assert 완화·skip·xfail로 우회 금지).

---

## 보고

RED 종료 시 **아래만** 보고한다.

| 항목 | 내용 |
|------|------|
| **Test-ID** | 예: D-01 |
| **FR · SC** | 예: FR-05, SC-1 |
| **FAIL 요약** | pytest 한 줄 + 실패 유형 (ImportError / AssertionError 등) |
| **변경 파일** | `tests/` 하위만 (경로 목록) |

예:

```
Test-ID: D-01 | FR-05, SC-1
FAIL: ModuleNotFoundError: No module named 'entity.validate_lines'
변경: tests/entity/test_d_validate_lines.py
```

---

## 금지

- **`src/` 수정** — RED는 `tests/`만 변경
- **Domain Mock on Logic Track** — `@patch` entity/control, boundary import
- **assert 완화** — 기대값 낮추기, 조건 삭제
- **`@pytest.mark.skip` / `xfail`** — 실패 우회
- **GREEN 구현** — “일단 통과시키기” 코드 작성
- **Mom Test 표면 문제** — 솔버·GUI·앱 FR 추가
