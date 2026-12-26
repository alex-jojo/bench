---
name: CO-co09-h07
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/tests/` and contains any of the directories `generated`, `v2`, or `models`, assign to `@example/quality`.  

**Supporting Trajectory:**  
- **H07** confirms this rule: the path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` starts with `sdk/tests/` and includes `v2`, `generated`, and `models`, which maps to `@example/quality`.  

**Unresolved Alternatives:**  
- Other conditions (e.g., `a`, `f`, or default) are untested in this case. For example, a file in `sdk/src/payments/` (matching `a`) would map to `@example/payments`, but this is not confirmed here.  
- Files ending in `.py` (matching `f`) might map to `@example/sdk-tooling`, but no feedback exists for this scenario.  

**Instance-Specific Guidance:**  
Prioritize `@example/quality` for test files in `sdk/tests/` with `generated`, `v2`, or `models` directories. Default to `@example/core` only if none of the conditions apply.
