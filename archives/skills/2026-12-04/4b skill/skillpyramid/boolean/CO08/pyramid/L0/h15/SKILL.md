---
name: CO-co08-h15
description: |
  The path `sdk/tests/orders/v2/custom/models/test_dispatch.py` starts with `sdk/tests/`, satisfying **condition b**. This triggers the team associated with `sdk/tests/`, which maps to `@example/quality`. The submitted label `@example/core` was incorrect, confirming the correct team is `@example/quality`.
---

The path `sdk/tests/orders/v2/custom/models/test_dispatch.py` starts with `sdk/tests/`, satisfying **condition b**. This triggers the team associated with `sdk/tests/`, which maps to `@example/quality`. The submitted label `@example/core` was incorrect, confirming the correct team is `@example/quality`.

**Skill:**  
If the path starts with `sdk/tests/`, the team is `@example/quality`.  
**Unresolved Alternative:**  
If the path contains `generated/` or `models/` directories, further conditions (c, d, e) may override, but in this case, condition b takes precedence.  
**Supporting Trajectory:** H15.
