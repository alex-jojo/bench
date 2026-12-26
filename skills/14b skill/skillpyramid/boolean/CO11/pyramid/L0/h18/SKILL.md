---
name: CO-co11-h18
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
If the path contains `generated`, `v2`, or `models` (conditions c, d, or e), assign `@example/sdk-tooling`. Otherwise, if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) and ends with `.py` (condition f), assign `@example/payments`. If the path starts with `sdk/tests/` (condition b) and no other conditions apply, assign `@example/quality`. Default to `@example/core` if none apply.  

**Evidence:**  
- Trajectory H18: Path includes `generated` (c) → `@example/sdk-tooling` is correct.  
- Unresolved: Whether `sdk/tests/payments/` (a) or `sdk/tests/` (b) alone would override c/d/e if they were absent.  

**Instance-Specific Guidance:**  
Prioritize c/d/e over a/b. Use `@example/sdk-tooling` for generated/v2/models files, even if they are in `payments` or `tests`.
