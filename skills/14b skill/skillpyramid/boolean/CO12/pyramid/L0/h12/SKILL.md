---
name: CO-co12-h12
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/tests/` (condition **b**), the owning team is **@example/quality**. This is supported by the feedback for trajectory **H12**, where the path `sdk/tests/orders/v1/custom/models/test_dispatch.py` was incorrectly labeled as `@example/payments`. The correct label must be `@example/quality` since the path satisfies condition **b**.  

**Unresolved Alternatives:**  
- Other conditions (e.g., presence of `models` or `v2` directories) might override this rule, but no evidence exists in this case.  
- The default team (`@example/core`) remains untested here.  

**Guidance:**  
For paths starting with `sdk/tests/`, prioritize `@example/quality` unless another condition (e.g., `generated`, `v2`, or `models` in any depth) applies.
