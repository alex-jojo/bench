---
name: CO-co11-h15
description: |
  Skill: Path to Team Assignment
---

### Skill: Path to Team Assignment

**Observations from H15:**
- Path: `sdk/src/payments/v2/generated/codecs/refund_codec.py`
- Facts: `a` (sdk/src/payments), `c` (generated), `d` (v2), `f` (ends with `.py`)
- Correct label: `@example/core`

**Provisional Rule:**
- **Condition 1:** If the path starts with `sdk/tests/` **AND** ends with `.py` → `@example/quality`
- **Condition 2:** If the path contains `generated`, `v2`, or `models` **AND** is **not** in `sdk/src/payments/` → `@example/sdk-tooling`
- **Condition 3:** If the path is in `sdk/src/payments/` **AND** does **not** contain `generated`, `v2`, or `models` → `@example/payments`
- **Default:** `@example/core`

**Explanation for H15:**
- `a` is true (path starts with `sdk/src/payments/`), and `c`/`d` are true (contains `generated` and `v2`). 
- **Condition 3** (`a` and **no** `c/d/e`) is **not** met because `c`/`d` are present. 
- **Condition 2** is **not** met because the path is in `sdk/src/payments/` (so `NOT a` is false). 
- **Condition 1** is false (not in `sdk/tests/`). 
- **Default** (`@example/core`) is applied.

**Unresolved Alternatives:**
- The rule assumes `generated`, `v2`, or `models` in non-`payments` paths imply `@example/sdk-tooling`. This may require testing with other paths to confirm.
