---
name: CO-co09-h16
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/src/payments/` (satisfying condition **a**), assign `@example/payments`. This takes precedence over other conditions like `generated` (c) or `v2` (d), which are irrelevant here.  

**Supporting Evidence:**  
- Trajectory H16: Path `sdk/src/payments/v2/generated/...` triggered condition **a** and was correctly labeled `@example/payments`.  

**Unresolved Alternatives:**  
- No evidence rules out other conditions (e.g., `generated` or `v2`) influencing the label in different contexts.  
- Default labels (e.g., `@example/core`) remain untested in this case.  

**Instance-Specific Guidance:**  
Prioritize condition **a** (payment module in `sdk/src/`) for labeling. Ignore deeper directory components like `v2` or `generated` unless **a** is false.
