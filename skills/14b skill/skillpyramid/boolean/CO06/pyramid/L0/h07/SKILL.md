---
name: CO-co06-h07
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/tests/` (condition b), assign `@example/core`. This is confirmed by trajectory H07, where the path `sdk/tests/orders/v1/generated/...` triggered the correct label `@example/core`.  

**Unresolved Alternatives:**  
- Other conditions (e.g., `generated`, `v2`, `models` directories) may map to `@example/sdk-tooling`, but this is untested here.  
- The `payments` directory (condition a) maps to `@example/payments`, but this path does not satisfy it.  
- Default `@example/quality` remains untested in this case.  

**Instance-Specific Guidance:**  
Prioritize condition b (`sdk/tests/` prefix) for `@example/core`. For other paths, check for `payments` (condition a) or generated/v2/models (c/d/e) in order.
