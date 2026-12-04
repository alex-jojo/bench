---
name: CO-co08-h14
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
If a file path contains both `v2` and `models` directories at any depth, assign it to `@example/payments`. This is supported by trajectory **H14**, where the path `sdk/src/orders/v2/custom/models/dispatch.py` (containing `v2` and `models`) was correctly labeled as `@example/payments`.  

**Unresolved Alternatives:**  
- Other combinations (e.g., `generated`, `v2`, or `models` alone) may map to different teams, but no evidence exists in this case.  
- The role of `f` (`.py` files) or `b` (`sdk/tests/` paths) remains untested here.  

**Instance-Specific Guidance:**  
Prioritize checking for `v2` **AND** `models` in the path first. If both are present, assign to `@example/payments`. Default to `@example/sdk-tooling` only if none of the conditions are met.
