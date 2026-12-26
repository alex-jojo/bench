---
name: CO-co06-h15
description: |
  **Skill:**
---

**Skill:**  
If a file's path contains both `generated` and `models` directories (at any depth), the team is **@example/core**.  

**Supporting Evidence:**  
- Trajectory H15: Path `sdk/tests/orders/v1/generated/models/test_dispatch.py` includes `generated` and `models` directories, and was correctly labeled `@example/core`.  

**Unresolved Alternatives:**  
- Other combinations (e.g., `generated` + `v2`, or `models` alone) might also map to `@example/core`, but this is untested.  
- The presence of `sdk/tests/` (condition b) does not override this rule in this case.  

**Instance-Specific Guidance:**  
Prioritize the presence of both `generated` and `models` directories over other conditions when assigning ownership.
