---
name: CO-co10-h05
description: |
  The file path `sdk/tests/orders/v1/custom/models/dispatch.test.ts` starts with `sdk/tests/`, satisfying condition **b**. According to the rules, this directly maps to the team `@example/quality`.
---

The file path `sdk/tests/orders/v1/custom/models/dispatch.test.ts` starts with `sdk/tests/`, satisfying condition **b**. According to the rules, this directly maps to the team `@example/quality`. 

**Skill:**  
If the path starts with `sdk/tests/`, the team is `@example/quality`. This is confirmed by the correct feedback for the given observation.  

**Unresolved Alternatives:**  
- If the path contains `generated/`, `v2/`, or `models/` directories (conditions c, d, e), the team would be `@example/sdk-tooling`.  
- If none of the conditions apply, the default team is `@example/core`.  

**Instance-Specific Guidance:**  
Check the first condition (a) for `payments` directories, then condition (b) for `sdk/tests/` paths. If (b) is true, use `@example/quality`.
