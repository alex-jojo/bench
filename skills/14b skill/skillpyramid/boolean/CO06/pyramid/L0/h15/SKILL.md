---
name: CO-co06-h15
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/tests/` (condition b) **and** contains a `generated` or `models` directory (conditions c or e) **and** the filename ends with `.py` (condition f), assign `@example/core`.  

**Observations from H15:**  
- Path starts with `sdk/tests/` (satisfies **b**).  
- Contains `generated` and `models` directories (satisfies **c** and **e**).  
- Filename ends with `.py` (satisfies **f**).  
- Correct label was `@example/core`, confirming the rule.  

**Unresolved Alternatives:**  
- No evidence yet for how `v2` (condition d) interacts with other conditions.  
- No feedback on paths that meet **a** (e.g., `sdk/src/payments/`) or other combinations.  

**Instance-Specific Guidance:**  
Prioritize **b AND (c OR e) AND f** for `@example/core`. Default to `@example/quality` or `@example/sdk-tooling` if none apply.
