---
name: CO-co08-h09
description: |
  **Skill:**
---

**Skill:**  
When a path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments` regardless of deeper directories like `v2` or `generated`. These deeper components only trigger `@example/sdk-tooling` if condition **a** is false.  

**Evidence:**  
- Trajectory H09: Path `sdk/src/payments/v2/generated/...` satisfies **a** (immediate `payments` directory after `sdk/src/`), so `@example/payments` is correct. The presence of `generated` and `v2` (conditions **c** and **d**) is irrelevant here because **a** takes precedence.  

**Unresolved Alternatives:**  
- If a path starts with `sdk/tests/` (condition **b**), assign to `@example/quality`.  
- If **a** and **b** are false but **c**, **d**, or **e** are true, assign to `@example/sdk-tooling`.  
- Default to `@example/core` otherwise.
