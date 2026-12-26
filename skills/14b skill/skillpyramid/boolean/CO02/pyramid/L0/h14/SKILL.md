---
name: CO-co02-h14
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/tests/` **and** the filename ends with `.py`, assign to `@example/quality`. Otherwise, check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (assign to `@example/payments`). If neither, check for any occurrence of `generated`, `v2`, or `models` in the path (assign to `@example/sdk-tooling`). Default to `@example/core` if none apply.  

**Supporting Trajectory:**  
- H14: `sdk/tests/payments/v1/.../test_refund_codec.py` → satisfies `sdk/tests/` (b) and `.py` (f) → `@example/quality` confirmed.  

**Unresolved Alternatives:**  
- No evidence yet for when `generated`, `v2`, or `models` occur without `sdk/tests/` or `payments`.  
- No examples of `@example/core` being used.
