---
name: CO-co02-h18
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
If the file path contains the `generated` directory, assign to `@example/quality`.  

**Observations:**  
- Trajectory H18 confirms that `generated` in the path (`sdk/tests/payments/v2/generated/...`) maps to `@example/quality`.  
- Other conditions (e.g., `sdk/tests/` or `payments`) are not part of the active rules for this instance, as the `generated` directory takes precedence.  

**Unresolved Alternatives:**  
- It is unclear if `v2` or `models` directories (conditions d/e) would override `generated` in other cases, as this example does not test them.  
- The role of `@example/sdk-tooling` or `@example/core` remains undefined in this instance.  

**Instance-Specific Guidance:**  
Prioritize `generated` (condition c) in the evaluation order for this instance.
