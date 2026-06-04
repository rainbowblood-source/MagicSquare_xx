# D-* Logic Track 테스트 ID (MagicSquare_1004)

> UI Track은 `U-*` (`test_u_*.py`). 본 문서는 **Logic `D-*`만**.

| ID | FR / INV | 요약 | 파일 (예정) |
|----|----------|------|-------------|
| **D-01** | FR-05, INV-05, SC-1 | 10줄 전부 검사; 대각선 2개 포함; 10줄 미만 경로 없음 | `tests/entity/test_d_validate_lines.py` |
| **D-02** | FR-07, INV-07, SC-2 | 합≠34 시 `행i`/`열j`/`대각선↘`/`대각선↙` 중 최소 1개 반환 | `tests/entity/test_d_failing_line.py` |
| **D-03** | FR-08, INV-06, SC-3 | 검사 순서: 행4 → 열4 → 대각선2 (테스트로 재현) | `tests/entity/test_d_check_order.py` |
| **D-04** | FR-06, INV-02 | 각 줄 합 MC(34) 판정; 통과 격자 → Pass | `tests/entity/test_d_magic_constant.py` |
| **D-05** | Skill | `sum_line(cells)` — 한 줄 합 | `tests/entity/test_d_sum_line.py` |
| **D-06** | Skill | `enumerate_check_lines(grid)` — 10줄 LineSpec 순서 | `tests/entity/test_d_enumerate_lines.py` |
| **D-07** | Control | `validate_lines` 유스케이스; entity 조합·결과 조립 | `tests/control/test_d_validate_usecase.py` |

**Mom Test L3 (우선 RED):** D-01 + D-02 — 행·열 OK, **대각선 1개만** 틀린 격자 → Fail + 대각선 줄 지목.
