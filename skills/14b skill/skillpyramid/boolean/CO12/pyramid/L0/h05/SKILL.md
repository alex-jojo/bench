---
name: CO-co12-h05
description: |
  **Skill:**
---

**Skill:**  
If a path starts with `sdk/tests/` and contains `generated`, `v2`, or `models` at any depth, the team is `@example/core` unless the path directly belongs to `payments` (i.e., `sdk/src/payments/` or `sdk/tests/payments/`). However, this rule is untested for cases where `payments` and `generated/models/v2` coexist.  

**Observations from H05:**  
- Path: `sdk/tests/payments/v1/generated/models/refund.test.ts`  
- Conditions:  
  - `a` (directory after `sdk/tests/` is `payments`) is **true**.  
  - `b` (starts with `sdk/tests/`) is **true**.  
  - `c` and `e` (contains `generated` and `models`) are **true**.  
- Despite `a` and `b` being true, the correct label was `@example/core`, implying that paths with `generated/models/v2` in `tests/payments` default to `@example/core` (possibly overriding `a`/`b`).  

**Unresolved Alternatives:**  
- Does `a` (payments directory) take precedence over `c`/`e` (generated/models/v2)? The example suggests not.  
- Is the presence of `generated/models/v2` in `tests` a definitive signal for `@example/core`? This requires further testing.  

**Instance-Specific Guidance:**  
For paths in `sdk/tests/payments/` with `generated`, `v2`, or `models`, default to `@example/core` unless explicitly overridden by a more specific rule.
