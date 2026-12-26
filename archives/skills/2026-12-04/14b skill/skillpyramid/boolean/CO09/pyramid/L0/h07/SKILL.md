---
name: CO-co09-h07
description: |
  **Skill:**
---

**Skill:**  
If the file path starts with `sdk/tests/`, assign to `@example/quality`.  

**Observations from H07:**  
- The path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` starts with `sdk/tests/` (condition **b** is true).  
- The correct label was `@example/quality`, confirming that **b** maps to this team.  

**Unresolved Alternatives:**  
- No evidence rules out other conditions (e.g., **c**, **d**, **e**) overriding **b** in other cases.  
- The role of **a** (payments) and **f** (.py files) remains untested in this instance.  

**Future Guidance:**  
Prioritize **b** (paths starting with `sdk/tests/`) for `@example/quality`. For other cases, evaluate **a**, **c**, **d**, **e**, or default to `@example/core` if no conditions match.
