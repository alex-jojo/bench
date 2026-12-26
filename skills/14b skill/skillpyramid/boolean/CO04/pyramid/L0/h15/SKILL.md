---
name: CO-co04-h15
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`), assign `@example/payments`. This is supported by trajectory **H15**, where the path `sdk/tests/payments/v1/...` satisfied condition **a** and correctly mapped to `@example/payments`.  

**Unresolved Alternatives:**  
- Other conditions (e.g., involving `generated`, `v2`, or `models` directories) or the default label remain untested in this case.  
- The presence of `test_` in the filename (fact **f**) or the `v1` directory (fact **d**) does not override the primary `payments` directory rule here.
