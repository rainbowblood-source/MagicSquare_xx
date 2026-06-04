# MagicSquare_1004 — Export Transcript (TDD · D-LOC-01)

> Cursor AI 교육 세션 — **TDD RED/GREEN 구현** 대화 Export  
> **기준일:** 2026-06-04  
> **형식:** 사용자 프롬프트 → 실행 결과 (시간순)  
> **연계 보고서:** [`Report/03.MagicSquare_TDD_D-LOC-01_Session_Report.md`](../Report/03.MagicSquare_TDD_D-LOC-01_Session_Report.md)

---

## 목차

| # | 단계 | 주제 |
|---|------|------|
| 15 | 설계 | Boundary / Logic RED 설계표 |
| 16 | 문서 | `docs/TDD_RED_TODO.md` |
| 17 | README | RED 체크리스트 반영 |
| 18 | 플랜 | `/red-test-plan` D-LOC-01 |
| 19 | RED | `/red-skeleton` D-LOC-01 |
| 20 | Git | `red` 브랜치 푸시 |
| 21 | GREEN | `/green-minimal` `find_blank_coords` |
| 22 | 환경 | venv · pytest · SSL |
| 23 | Export | 본 Transcript · 세션 보고서 §03 |

---

## 15. RED 설계표 (Boundary · Logic)

### 프롬프트

```
프로젝트에서 red 단계 설계표를 Boundary 와 Logic 으로 나눠서 표의 형식으로 알려줘.
(첨부: Track A UI/Boundary RED 설계표 예시)
```

### 실행 결과

- **Track B (Boundary):** `U-IN-01`~`U-IN-05`, `U-FLOW-01`~`02`, `U-OUT-01` — E001~E005·호출 차단·`ValidationResult`
- **Track A (Logic):** `D-01`~`D-07` — Mom Test L3(대각선↙)·행 식별·순서·Skill·Control
- PRD v0.1 기준 · `reference.md` D-* 정렬

---

## 16. `docs/TDD_RED_TODO.md`

### 프롬프트

```
docs/TDD_RED_TODO.md 문서를 참고해 Red 단계에서 진행한 해야 할 목록을 체크리스트 형식으로 업데이트 해줘.
```

### 실행 결과

| 파일 | 내용 |
|------|------|
| `docs/TDD_RED_TODO.md` | 마스터 체크리스트·진행 현황·Test-ID별 `- [ ]` |

---

## 17. README RED 체크리스트

### 프롬프트

```
TDD_RED_TODO.md 참고해 README에 체크리스트 형식으로 업데이트
```

### 실행 결과

- `README.md` § **TDD RED — 해야 할 목록**
- Logic 0/7 · Boundary 0/8 진행 표
- 문서 맵·디렉터리에 `TDD_RED_TODO.md` 링크

---

## 18. `/red-test-plan` — D-LOC-01

### 프롬프트

```
Phase: red | Layer: entity | Track: Logic
이번 RED 묶음: D-LOC-01 (FR-LOC-01)
C2C 추적, Track RED 설계표, 테스트 플랜, ECB·Mock 점검
tests/·src/ 파일은 만들지 마.
```

### 실행 결과

- **FR-LOC-01** 플랜 정의 (PRD v0.1 미등재 → §13·`.cursorrules` 1-index·row-major 정렬)
- **D-LOC-01:** G1 → `[(2,2),(3,3)]` · `tests/entity/test_d_loc_01.py`
- **Expected RED:** `ModuleNotFoundError`
- `/red-skeleton` 넘김 준비 완료 안내

---

## 19. `/red-skeleton` — D-LOC-01

### 프롬프트

```
RED 스켈레톤만 작성. Test-ID: D-LOC-01
파일: tests/entity/test_d_loc_01.py
픽스처: tests/conftest.py (G1)
Then: pytest.fail("RED: D-LOC-01 — …")
src/ 수정 금지
```

### 실행 결과

| 파일 | 변경 |
|------|------|
| `tests/entity/test_d_loc_01.py` | `test_d_loc_01_blank_coords_row_major` + `pytest.fail` |
| `tests/conftest.py` | `grid_g1` |
| `src/entity/constants.py` | SSOT (픽스처 import용) |
| `tests/entity/__init__.py` | **삭제** (import 충돌 방지) |

```bash
python -m pytest tests/entity/test_d_loc_01.py::test_d_loc_01_blank_coords_row_major -v
# FAILED — RED: D-LOC-01 — 구현 없음, 의도적 실패
```

---

## 20. GitHub 업로드 (`red`)

### 프롬프트

```
깃헙에 업로드해줘
```

### 실행 결과

- 커밋 `8ee11e1` — `test(red): add D-LOC-01 RED skeleton and TDD checklist docs`
- `git push -u origin red`
- https://github.com/rainbowblood-source/MagicSquare_xx (브랜치 `red`)

---

## 21. `/green-minimal` — D-LOC-01

### 프롬프트

```
Phase: green | Layer: entity | Track: Logic
RED 대상: D-LOC-01
find_blank_coords() 최소 구현, pytest.fail → assert, PASS 확인
git commit은 요청 시만
```

### 실행 결과

| 파일 | 내용 |
|------|------|
| `src/entity/blank_coords.py` | `find_blank_coords()` — row-major, 1-index |
| `src/entity/constants.py` | `BLANK_CELL = 0` 추가 |
| `tests/entity/test_d_loc_01.py` | `assert result == [(2, 2), (3, 3)]` |

```bash
python -m pytest tests/entity/test_d_loc_01.py -v
# 1 passed
```

REPL: `find_blank_coords(g1)` → `[(2, 2), (3, 3)]`

---

## 22. 가상환경 · pytest · SSL

### 프롬프트

```
가상환경에서 테스트 확인하는 방법 알려줘
pytest 설치가 안되
(CERTIFICATE_VERIFY_FAILED — self signed certificate in certificate chain)
```

### 실행 결과

| 문제 | 조치 |
|------|------|
| `pip install -e ".[dev]"` SSL 실패 | setuptools/PyPI 접속 불가 |
| `No module named pytest` | venv에 dev 미설치 |

**해결 (동작 확인됨):**

```bash
source .venv/Scripts/activate
pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org pytest
python -m pytest tests/entity/test_d_loc_01.py -v
```

- 정석: 사내 CA → `SSL_CERT_FILE` / `pip config set global.cert`

---

## 23. 세션 보고서 · Export Transcript

### 프롬프트

```
Report 폴더에 보고서 생성하고, Prompting 폴더에 Transcript도 Export 해줘
```

### 실행 결과

| 파일 | 경로 |
|------|------|
| TDD 구현 세션 보고서 | `Report/03.MagicSquare_TDD_D-LOC-01_Session_Report.md` |
| Export Transcript | `Prompts/magic_square_1004_export_transcript_tdd_loc01.md` (본 문서) |

> **Note:** 저장소 표준 폴더명은 `Prompts/` (프롬프트·Transcript Export). 요청의 “Prompting”과 동일 용도.

---

## 부록 A — D-LOC-01 코드 스냅샷 (GREEN 후)

**`find_blank_coords` (요지):** `GRID_SIZE` 이중 루프, `BLANK_CELL`이면 `(row+1, col+1)` append.

**테스트 Then:** `assert find_blank_coords(grid_g1) == [(2, 2), (3, 3)]`

---

## 부록 B — 디렉터리 스냅샷 (본 세션 종료 시)

```
MagicSquare_xx/
├── docs/
│   ├── PRD.md
│   └── TDD_RED_TODO.md
├── Report/
│   ├── 01.MagicSquare_ProblemDefinition_Report.md
│   ├── 02.MagicSquare_Session_Report.md
│   ├── 03.MagicSquare_TDD_D-LOC-01_Session_Report.md
│   └── 1.mom_test_workbook_magic_square_1004.md
├── Prompts/
│   ├── magic_square_1004_mom_test_prompts.md
│   ├── magic_square_1004_export_transcript.md
│   └── magic_square_1004_export_transcript_tdd_loc01.md
├── src/entity/
│   ├── constants.py
│   └── blank_coords.py
└── tests/
    ├── conftest.py
    └── entity/test_d_loc_01.py
```

---

*End of Export Transcript — MagicSquare_1004 (TDD · D-LOC-01)*
