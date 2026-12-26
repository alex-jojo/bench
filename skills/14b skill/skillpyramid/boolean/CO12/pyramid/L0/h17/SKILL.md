---
name: CO-co12-h17
description: |
  Skill for Future Cases
---

### Skill for Future Cases
If the path starts with `sdk/tests/` **and** contains a `models` directory component at any depth, assign to `@example/quality`.  
Otherwise, if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.  
If neither applies, default to `@example/core` unless another condition (e.g., `generated` or `v2`) explicitly matches a team.

**Supporting Evidence**:  
- Trajectory H17: `sdk/tests/payments/v1/custom/models/refund.test.ts` contains `models` (satisfies **e**) and starts with `sdk/tests/` (satisfies **b**). The correct label is `@example/quality`, not `@example/payments`.  
- This overrides the earlier assumption that `payments` in the path implies `@example/payments`.  

**Unresolved Alternatives**:  
- What if `models` is nested under `generated` or `v2`? (e.g., `generated/models/file.py`)  
- Does `v2` or `generated` ever override `models` in determining the team?  

**Instance-Specific Guidance**:  
Prioritize `@example/quality` for test files with `models` in their path, even if they are under `payments`.
