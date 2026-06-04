---
name: magic-square-tdd
description: MagicSquare_1004 Dual-Track TDD·ECB 개발 시 Agent가 따를 절차
---

# MagicSquare_1004 — Dual-Track TDD Skill

단일 출처: `docs/PRD.md`, `Report/01.MagicSquare_ProblemDefinition_Report.md`, `.cursorrules`.  
D-* 테스트 ID 목록: [reference.md](reference.md)

---

## 언제 이 Skill을 켜는지

다음 **하나라도** 해당하면 본 Skill을 **즉시** 적용한다.

| 트리거 | 예 |
|--------|-----|
| TDD 사이클 | “RED/GREEN/REFACTOR”, “테스트 먼저”, “TDD로 구현” |
| Track·Layer | `entity` / `control` / `boundary`, Logic Track, UI Track |
| 도메인 구현 | `validate_lines`, 10줄 검증, MC=34, 대각선, `int[4][4]` |
| 테스트 작성 | `test_d_*`, `test_u_*`, `D-*`, `U-*`, pytest |
| ECB·Mock | “ECB”, “Dual-Track”, “boundary mock”, import 방향 |

**켜지 않음:** Mom Test 인터뷰만, 문서만 수정, git push/commit(사용자 미요청), 솔버·GUI·앱( v0.1 Out of Scope).

작업 시작 시 **한 줄 선언** (필수):

```
Phase: RED|GREEN|REFACTOR · Layer: entity|control|boundary · Track: Logic|UI · Test-ID: D-xx|U-xx
```

---

## Logic Track vs UI Track

| 항목 | Logic Track | UI Track |
|------|-------------|----------|
| **Layer** | `entity`, `control` | `boundary` |
| **소스** | `src/entity/`, `src/control/` | `src/boundary/` |
| **테스트** | `tests/entity/`, `tests/control/` | `tests/boundary/` |
| **파일명** | `test_d_*.py` | `test_u_*.py` |
| **테스트 ID** | `D-*` | `U-*` |
| **Mock** | **Domain Mock 금지** | **Mock 허용** (Control/Entity 주입) |
| **RED에서 import** | Boundary·GUI **금지** | Boundary I/O만; **비즈니스 규칙 넣지 않음** |
| **검증 대상** | 10줄 합·순서·줄 식별 (FR-05~08) | E001~E007·입출력 형식 (FR-01~04) |
| **상수** | `constants.py` SSOT only | MC 리터럴 직접 사용 금지 |

---

## ECB · Mock · E001~E007

### ECB (의존 방향)

```
boundary → control → entity
```

| Layer | 역할 | import |
|-------|------|--------|
| **entity** | 불변조건·10줄 판정·순수 계산 | **외부 레이어 import 금지** |
| **control** | 유스케이스·Entity 호출·결과 조립 | entity만 |
| **boundary** | I/O·E001~E007·형식 매핑 | control (필요 시 entity는 control 경유) |

### Mock

| 위치 | 허용 | 금지 |
|------|------|------|
| Logic 테스트 | 없음 (실제 entity/control) | `@patch` entity/control, Boundary import |
| UI 테스트 | Control/Entity **주입·Mock** | Logic 규칙을 boundary 테스트에 중복 구현 |

### E001~E007 (Boundary 전담)

| 코드 | 의미 | entity | control | boundary |
|------|------|--------|---------|----------|
| E001 | 4×4 크기 위반 | **처리 금지** | throw 금지 | **검증·throw** |
| E002 | 빈칸(`0`) ≠ 2 | **처리 금지** | throw 금지 | **검증·throw** |
| E003 | 값 범위 위반 | **처리 금지** | throw 금지 | **검증·throw** |
| E004 | 1~16 중복 | **처리 금지** | throw 금지 | **검증·throw** |
| E005 | 출력/계약 형식 위반 | **처리 금지** | throw 금지 | **검증·throw** |
| E006 | 10줄 합≠MC 등 도메인 | 판정만 (throw 아님) | 흐름 위임 | **에러 매핑** |
| E007 | 해 없음·완성 불가 | — | — | **검증·throw** |

- **entity**는 Boundary **통과 입력**만 가정; E001~E005 분기·메시지 **작성 금지**.
- **Control**은 E001~E007 **throw 금지** — boundary에 위임.

---

## RED (5~7단계)

1. **선언** — Phase=RED, Layer, Track, Test-ID (`D-*` 또는 `U-*`).
2. **FR·SC 확인** — PRD에서 해당 FR/INV/SC 한 줄 인용.
3. **Track 분기** — Logic: boundary import 없는 테스트만 / UI: I/O·에러 계약만.
4. **테스트 파일** — `tests/{entity|control|boundary}/test_{d|u}_*.py` 생성; docstring에 Test-ID.
5. **실패 assert** — Mom Test 시나리오 반영 (예: 대각선 1개 틀림 → `Fail` + `대각선↙`).
6. **실행·실패 확인** — 아래 Test Loop **RED 명령**; **ImportError/AssertionError** 확인.
7. **금지 확인** — skip/xfail/assert 완화/Logic `@patch` 없음; GREEN 구현 **아직 하지 않음**.

---

## GREEN (5~7단계)

1. **선언** — Phase=GREEN, 동일 Layer·Track·Test-ID.
2. **최소 구현** — **해당 RED 1개**만 통과하는 코드 (YAGNI).
3. **Layer 준수** — entity에 I/O·E001~E005 없음; MC=`constants.py` import.
4. **구현 위치** — Logic: `src/entity/` 또는 `src/control/` / UI: `src/boundary/`.
5. **실행·통과** — Track별 pytest (아래 Test Loop **GREEN 명령**).
6. **회귀** — 해당 Track 전체 + (가능하면) `pytest` 전체.
7. **미완 RED** — 다른 실패 테스트가 있으면 **이번 GREEN 범위에 포함하지 않음**.

---

## REFACTOR (5~7단계)

1. **선언** — Phase=REFACTOR; **테스트 변경 없음** (행동 동일).
2. **중복 제거** — `LineSpec`, `enumerate_check_lines`, `sum_line` 등 Skill 분리.
3. **SSOT 점검** — `34`/`16`/`4` 리터럴 entity·control에 없음.
4. **import 점검** — entity → boundary|control 없음; Logic 테스트 → boundary 없음.
5. **추적** — Test-ID ↔ FR/INV 주석 유지.
6. **전체 pytest** — Test Loop **REFACTOR 명령**; 전부 green.
7. **완료 보고** — 아래 체크리스트 출력.

---

## Test / Review Loop

| 시점 | 명령 | 기대 |
|------|------|------|
| **RED 직후** | `pytest tests/{entity|control|boundary}/test_{d|u}_<file>.py -v --tb=short` | **FAIL** (1 tests failed) |
| **RED (Track)** | Logic: `pytest tests/entity tests/control -v --tb=short` | 신규 RED 포함 시 FAIL |
| **GREEN 직후** | 동일 파일 `-v` | **PASS** |
| **GREEN (Track)** | Logic: `pytest tests/entity tests/control -ra` / UI: `pytest tests/boundary -ra` | Track **전부 PASS** |
| **REFACTOR 후** | `pytest -ra` (프로젝트 루트) | **0 failed** |
| **사이클 종료** | `pytest -ra` | collected N, **N passed** |
| **Review (선택)** | `pytest -ra --co -q` | Test-ID·파일명 PRD와 대조 |

설치 (최초 1회): `pip install -e ".[dev]"`

**금지:** RED에서 전체 green 맞추려 skip/xfail; Logic 테스트에서 `@patch`로 boundary 우회.

---

## 완료 보고 항목

사이클·기능 단위 종료 시 **아래 표를 채워** 사용자에게 보고한다.

| 항목 | 내용 |
|------|------|
| **Phase** | RED / GREEN / REFACTOR (마지막 완료 phase) |
| **Layer · Track** | 예: entity · Logic |
| **Test-ID** | 예: D-01 (→ [reference.md](reference.md)) |
| **FR · SC** | 예: FR-05, SC-1 |
| **변경 파일** | `tests/...`, `src/...` 목록 |
| **pytest 결과** | 명령 + passed/failed 수 |
| **ECB 준수** | entity import 위반 없음 Y/N |
| **E001~E005 in entity** | 없음 Y/N |
| **Mock 사용** | Logic: 없음 / UI: Mock 여부 |
| **다음 RED** | 예: D-02 줄 식별 |

---

## 금지 (Skill 전역)

- assert 완화, `@pytest.mark.skip`, `xfail`, Logic `@patch` 우회
- entity에 print·파일 I/O·E001~E005
- Mom Test **표면 문제**(앱·GUI 목적)를 FR로 추가
- `git commit` / `git push` — **사용자 명시 요청 시만**
- v0.1 Out of Scope: 솔버, GUI, `int[6]` 완성

---

## 추가 자료

- D-* 테스트 ID: [reference.md](reference.md)
- 도메인·오류·아키텍처: `.cursorrules`, `docs/PRD.md`
