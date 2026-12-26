---
name: CO-co06-h13
description: |
  Provisional Skill for Path Labeling
---

### Provisional Skill for Path Labeling

**Observation from Trajectory H13**:  
The path `sdk/src/payments/v1/custom/models/refund.ts` starts with `sdk/src/payments/`, satisfying **condition a** (directory after `sdk/src/` is `payments`). This maps directly to the label `@example/payments`. The presence of `models` (condition e) and `v1` (not condition d) does not override condition a, as the three conditions are evaluated in order. The submitted label `@example/sdk-tooling` was incorrect, confirming that **condition a takes precedence** over other conditions.

**Rule Established**:  
If a path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the label is **always** `@example/payments`, regardless of deeper directory components like `models` or `v1`. Conditions c, d, and e are only evaluated if **none** of the earlier conditions (a, b) are met.

**Unresolved Alternatives**:  
- What if a path satisfies both condition a and a later condition (e.g., `sdk/src/payments/models/file.py`)? The rules state that **only the first true condition** is used, so condition a would still override.  
- The exact order of conditions (a, b, then e/f) must be preserved for consistency.  

**Future Guidance**:  
For paths starting with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments` immediately. Only consider other conditions (e.g., `models`, `generated`) if **none** of the earlier conditions apply.
