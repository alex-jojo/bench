---
name: CO-co06-h08
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/tests/`, the team is **@example/core**. This is supported by trajectory **H08**, where the path `sdk/tests/orders/v1/custom/models/test_dispatch.py` correctly mapped to `@example/core` due to the `sdk/tests/` prefix. Other factors like `models` or `.py` in the path do not override this rule.  

**Unresolved Alternatives:**  
- Could `sdk/tests/` paths with `generated` or `v2` directories map to a different team?  
- Does the presence of `models` or `.py` ever override the `sdk/tests/` rule?  

**Instance-Specific Guidance:**  
Prioritize the `sdk/tests/` prefix as the primary indicator for `@example/core`. Treat `generated`, `v2`, or `models` as secondary factors only if explicitly tied to other conditions.
