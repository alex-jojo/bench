---
name: CO-co06-h07
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
If the path starts with `sdk/tests/` (condition b) **and** contains a `generated` directory component (condition c), label it `@example/core`.  

**Observations from Trajectory H07:**  
- Path: `sdk/tests/orders/v1/generated/codecs/dispatch_codec.test.ts`  
  - Satisfies **b** (starts with `sdk/tests/`) and **c** (contains `generated`).  
  - Correct label: `@example/core`.  

**Unresolved Alternatives:**  
- Could the presence of `generated` alone (without `sdk/tests/`) map to another label?  
- Are there other combinations of conditions (e.g., `b` with `d` or `e`) that might also map to `@example/core`?  

**Instance-Specific Guidance:**  
Prioritize `b AND c` for `@example/core`. Further data is needed to confirm exclusivity or conflicts with other conditions.
