---
name: CO-co09-h01
description: |
  Provisional Skill
---

### Provisional Skill

If the directory immediately after `sdk/src/` or `sdk/tests/` is **exactly** `payments` (i.e., the path starts with `sdk/src/payments/` or `sdk/tests/payments/`), assign the label `@example/payments`. This is supported by trajectory **H01**, where the path `sdk/tests/payments/v2/...` satisfies condition **a** and was correctly labeled as `@example/payments`.

**Unresolved Alternatives**:  
- If a path starts with `sdk/tests/` but does **not** immediately follow with `payments` (e.g., `sdk/tests/utils/...`), the evaluation would fall to the next condition. However, this case is untested in the provided trajectory.  
- The presence of `generated`, `v2`, or `models` in deeper directories (e.g., `sdk/src/payments/v2/models/...`) would not override condition **a** unless it appears in a higher-level directory.  

**Instance-Specific Guidance**:  
Prioritize condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`). Only evaluate other conditions (e.g., `b`, `c`, `d`, `e`, `f`) if **a** is false.
