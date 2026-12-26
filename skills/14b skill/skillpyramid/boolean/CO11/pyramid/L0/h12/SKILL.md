---
name: CO-co11-h12
description: |
  Provisional Skill for Future Cases
---

### Provisional Skill for Future Cases

**Observation:**  
The path `sdk/tests/payments/v2/generated/models/refund.test.ts` was correctly labeled `@example/core`. This path satisfies:  
- **Condition b** (`starts with sdk/tests/`)  
- **Condition c** (`contains generated`)  
- **Condition d** (`contains v2`)  
- **Condition e** (`contains models`)  

**Rule Established:**  
If a path **starts with `sdk/tests/`** and **contains any of `generated`, `v2`, or `models`**, label it `@example/core`.  

**Unresolved Alternatives:**  
- What if a path starts with `sdk/tests/` but **does not** contain `generated`, `v2`, or `models`? (Would it fall to `@example/payments` or the default?)  
- What if a path starts with `sdk/src/payments/` (satisfies **a**) but also contains `generated` (satisfies **c**)? (Condition **a** would take precedence over **c** due to evaluation order.)  

**Instance-Specific Guidance:**  
Prioritize the **`sdk/tests/`** prefix with nested `generated`, `v2`, or `models` directories for `@example/core`. Otherwise, use the default or other conditions in order.
