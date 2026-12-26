---
name: CO-co01-h17
description: |
  Provisional Skill for Path Interpretation
---

### Provisional Skill for Path Interpretation

**Observation:**  
In trajectory H17, the path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` starts with `sdk/tests/` (condition **b** is true). The submitted label `@example/payments` was incorrect, ruling out that label for this case. The presence of `generated`, `v2`, and `models` in the path (conditions **c**, **d**, **e**) suggests generated code or tooling-related logic, which may not map to `@example/payments`.

**Rule:**  
If a path starts with `sdk/tests/` (condition **b**), **do not assign** `@example/payments` unless the directory immediately after `sdk/tests/` is `payments` (condition **a**). In this case, the directory was `orders`, not `payments`, so **b** alone does not justify `@example/payments`.

**Unresolved Alternatives:**  
- The presence of `generated`, `v2`, and `models` might align with `@example/sdk-tooling` (generated code) or `@example/core` (model definitions).  
- No direct evidence links this path to `@example/quality` (tests may be owned by quality, but this requires further validation).  

**Caveat:**  
This rule applies only to paths starting with `sdk/tests/` and excludes `@example/payments` unless condition **a** explicitly applies. Other conditions (e.g., **c**, **d**, **e**) may still require evaluation for team assignment.  

**Supporting Trajectory ID:** H17.
