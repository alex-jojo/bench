---
name: CO-co04-h03
description: |
  Skill:
---

### Skill:  
If the file path starts with `sdk/tests/`, assign it to `@example/quality`. This takes precedence over other conditions like the presence of `generated`, `models`, or `v2` directories.  

**Supporting Evidence**:  
- Trajectory H03: The path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` starts with `sdk/tests/` (condition **b** is true), leading to the correct label `@example/quality`.  

**Unresolved Alternatives**:  
- It’s unclear whether paths containing `generated`, `models`, or `v2` (conditions **c**, **d**, **e**) would override this rule if condition **b** were false. This scenario has not been tested.  

**Instance-Specific Guidance**:  
- Prioritize condition **b** (path starts with `sdk/tests/`) first. If true, assign to `@example/quality` regardless of other directory components.
