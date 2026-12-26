---
name: CO-co09-h08
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/tests/payments/`, the team is `@example/payments` (condition a). Other factors like `generated`, `v2`, or `models` in the path do not override this.  

**Observation from H08:**  
The path `sdk/tests/payments/v2/generated/models/test_refund.py` satisfies condition a (directory after `sdk/tests/` is `payments`). The correct label is `@example/payments`, not `@example/quality`.  

**Unresolved Alternatives:**  
- Could there be a rule where `generated` or `v2` implies a different team? Not in this case, as condition a takes precedence.  
- Could `test_` in the filename imply `@example/quality`? No, as the filename is irrelevant for condition a.  

**Instance-Specific Guidance:**  
Always prioritize condition a (path starts with `sdk/tests/payments/`) over other factors. Use `@example/payments` for such paths.
