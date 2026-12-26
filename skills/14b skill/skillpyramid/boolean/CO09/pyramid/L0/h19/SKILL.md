---
name: CO-co09-h19
description: |
  Skill Induction
---

### Skill Induction

**Observation:**  
In trajectory `H19`, the path `sdk/src/orders/v2/custom/models/dispatch.py` was correctly labeled `@example/core`. This path includes the presence of `v2` (d), `models` (e), and ends with `.py` (f), but none of the three conditions triggered the labels `@example/payments`, `@example/quality`, or `@example/sdk-tooling`. This implies the conditions were structured to **exclude** these facts in this case, leading to the default label `@example/core`.

**Provisional Skill:**  
If a file path contains `v2` or `models` directories **and** ends with `.py`, but does **not** match any of the three explicit conditions for `@example/payments`, `@example/quality`, or `@example/sdk-tooling`, assign the default label `@example/core`.  

**Unresolved Alternatives:**  
- It is unclear whether the presence of `v2` and `models` alone would trigger a different label under other conditions (e.g., if combined with `generated` or `payments`).  
- The exact structure of the three conditions for this instance remains ambiguous, as the example does not fully align with the stated rules for fact usage.  

**Instance-Specific Guidance:**  
Prioritize the default label `@example/core` for files in non-payments modules with `.py` extensions, unless explicitly matched by other conditions (e.g., `generated` directories or `sdk/tests/`).
