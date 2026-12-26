---
name: CO-co06-h10
description: |
  **Skill:**
---

**Skill:**  
If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition **a**), assign `@example/payments`, regardless of other path components. This overrides other conditions like `v2` (d) or `tests` (b).  

**Supporting Trajectory:**  
- **H10** confirms that paths under `sdk/tests/payments/` (satisfying **a**) map to `@example/payments`, not `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- The presence of `v2` (d) and `.py` (f) might suggest other teams, but **a** takes precedence. No evidence yet confirms if `v2` or `tests` alone would override **a**.  

**Instance-Specific Guidance:**  
Prioritize **a** (payments directory) first. Only if **a** is false, evaluate other conditions (e.g., `generated`/`models` for `@example/core`, or `tests` for `@example/quality`).
