---
name: CO-co09-h01
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, assign `@example/payments`. This is supported by trajectory **H01**, where the path `sdk/tests/payments/v2/...` satisfied condition **a** (directory after `sdk/tests/` is `payments`) and correctly mapped to `@example/payments`.  

**Unresolved Alternatives:**  
- Condition **b** (path starts with `sdk/tests/`) could also apply here, but **a** takes precedence.  
- Other conditions (e.g., **d** for `v2`) are not tested in this case and may influence other paths.  

**Guidance:**  
Prioritize **a** when the immediate directory after `sdk/src/` or `sdk/tests/` is `payments`, regardless of deeper components like `v2` or `tests`. Use fallback conditions only if **a** is false.
