---
name: CO-co08-h07
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/tests/` **AND** contains any of the directories `generated`, `v2`, or `models`, assign to `@example/core`.  

**Supporting Trajectory:**  
- **H07**: The path `sdk/tests/payments/v2/generated/models/test_refund.py` satisfies `b` (starts with `sdk/tests/`) and contains `generated`, `v2`, and `models` (facts c, d, e). The correct label was `@example/core`, confirming this rule.  

**Unresolved Alternatives:**  
- It is unclear whether other combinations (e.g., `sdk/src/` with `generated`) map to different teams. This rule applies only to `sdk/tests/` paths with generated/v2/models.  
- The presence of `payments` in the path (fact a) does not override this condition in this case.
