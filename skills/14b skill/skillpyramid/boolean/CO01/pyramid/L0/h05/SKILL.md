---
name: CO-co01-h05
description: |
  Provisional Skill
---

### Provisional Skill
**If the path starts with `sdk/tests/`, the team is `@example/core`.**

**Observations from Trajectory H05**:  
- The path `sdk/tests/orders/v1/custom/models/test_dispatch.py` starts with `sdk/tests/`, satisfying condition **b**.  
- No higher-priority condition (e.g., **a** or **c/d/e**) was met, so **b** determined the label.  
- The correct label `@example/core` confirms this rule.  

**Unresolved Alternatives**:  
- Could other conditions (e.g., `generated`, `v2`, `models`) override this rule? Not in this case, but untested.  
- Example: A path like `sdk/tests/generated/models/file.py` might trigger **c** and **e**, but **b** would still take precedence unless the conditions for **c/d/e** are prioritized higher (unconfirmed).  

**Instance-Specific Guidance**:  
- Prioritize **b** (paths starting with `sdk/tests/`) for `@example/core`.  
- Test edge cases where `sdk/tests/` paths also contain `generated`, `models`, or `v2` to confirm **b** remains the dominant condition.
