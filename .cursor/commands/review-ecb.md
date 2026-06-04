# Review ECB — 코드 수정 금지

MagicSquare_1004 · **읽기 전용** ECB·계약 리뷰 (파일 **수정·생성·삭제 금지**)

단일 출처: `docs/PRD.md`, `.cursorrules`, `.cursor/skills/magic-square-tdd/SKILL.md`

---

## 필수 선언

**응답 첫 줄** (그대로 출력):

```
Mode: review-ecb | Scope: src/ tests/ | Code change: forbidden
```

---

## 절차

1. **범위 확인** — 사용자가 지정한 경로, 또는 `src/{entity,control,boundary}/`, `tests/{entity,control,boundary}/` 전체.
2. **정적 스캔** — import 문, 리터럴 `34`/`16`/`4`, E001~E007 분기, `@patch`/`Mock`, `int[6]`·좌표 사용처 grep/읽기.
3. **체크 5항** — 아래 표 기준으로 **위반만** 기록; 위반 없으면 `—`.
4. **결과 표** — 아래 **리뷰 표** 형식으로만 출력 (수정 제안은 **파일·패치 없이** 한 줄 코멘트).
5. **요약** — 위반 건수 · 심각도(🔴 계약 / 🟡 관례).

**코드 diff·자동 수정·pytest 실행으로 “고치기” 금지** — 발견·보고만.

---

## 체크 항목 (기준)

| # | 체크 | Pass 기준 | 위반 예 |
|---|------|-----------|---------|
| **C1** | **import 방향** | `boundary → control → entity`; **entity**는 boundary/control import **없음**; control은 entity만 | `entity`에서 `from boundary...`; control→boundary 역방향 |
| **C2** | **entity E001~E005** | entity/control에 E001~E005 **검증·throw·메시지 없음**; boundary만 처리 | entity에서 격자 크기/빈칸 개수 raise |
| **C3** | **int[6] 1-index** | 완성 출력 `[r1,c1,n1,r2,c2,n2]`; 좌표 **1-index**; row-major 첫 빈칸→둘째 | `0-index` 좌표, 길이≠6, 순서 역전 |
| **C4** | **MagicConstant SSOT** | `34`/`16`/`4` 리터럴은 **`src/entity/constants.py`(동등)만**; entity·control·tests는 import | `if total == 34`, `range(4)` 산재 (constants 미사용) |
| **C5** | **Logic Track Domain Mock** | `tests/entity`, `tests/control`에 `@patch` entity/control·boundary import **없음** | Logic 테스트에서 `patch("entity...")` |

---

## 리뷰 표 (출력 형식)

위반·의심 항목만 행 추가. **없으면** “위반 없음” 한 줄.

| 심각 | 체크 | 파일:줄 | 위반 내용 | 계약/규칙 |
|------|------|---------|-----------|-----------|
| 🔴 | C1 | `src/entity/foo.py:3` | `from boundary import ...` | ECB import |
| 🔴 | C2 | `src/entity/validate.py:12` | `raise E001` | entity E001~E005 금지 |
| 🔴 | C3 | `src/boundary/out.py:8` | `c1=0` (0-index) | int[6] 1-index |
| 🟡 | C4 | `src/control/x.py:20` | literal `34` | MagicConstant SSOT |
| 🔴 | C5 | `tests/entity/test_d_x.py:5` | `@patch("entity.validate_lines")` | Logic Domain Mock |

**심각도:** 🔴 = ECB·계약 위반 · 🟡 = SSOT·관례 (리팩터 권장)

---

## 스캔 참고 (bash, 읽기만)

```bash
cd c:/DEV/MagicSquare_xx

# C1 — entity/control 역import
rg "from (boundary|control)" src/entity/
rg "from boundary" src/control/

# C2 — E001~E005 in entity/control
rg "E00[1-5]" src/entity/ src/control/

# C4 — MC 리터럴 (constants 제외)
rg "\b(34|16)\b" src/ --glob "!**/constants.py"

# C5 — Logic Mock
rg "@patch|Mock\(" tests/entity/ tests/control/
```

---

## 보고

| 항목 | 내용 |
|------|------|
| **Scope** | 리뷰한 경로 |
| **위반 건수** | 🔴 n · 🟡 n |
| **리뷰 표** | 위 형식 |
| **한 줄 결론** | Pass / Fail (🔴 1건 이상 → Fail) |

---

## 금지

- **`src/` · `tests/` 파일 수정** — 리뷰 전용
- **위반 자동 수정·GREEN 제안 코드 블록** — 표와 한 줄 코멘트만
- **git commit / push** — 사용자 요청 시만
- **Skill 파일 생성** — 본 커맨드 범위 아님
