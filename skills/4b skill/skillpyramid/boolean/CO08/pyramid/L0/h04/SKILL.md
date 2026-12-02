---
name: CO-co08-h04
description: |
  Skill Induction:
---

The correct team for the file path `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts` is determined by **Condition a**, as the directory `payments` immediately follows `sdk/tests/`. This matches the rule that the module is derived from the first `payments` directory after `sdk/src/` or `sdk/tests/`. 

### Skill Induction:
**Observation:** When a file path starts with `sdk/tests/payments/`, the team is `@example/payments`.  
**Evidence:** The path `sdk/tests/payments/...` satisfies Condition a, which takes precedence over other conditions (e.g., `generated`, `v2`, or `models` directories).  
**Unresolved Alternative:** If the path contained `generated/models/` or `v2/`, those conditions might override a, but in this case, they do not.  

**Skill:**  
If the path starts with `sdk/tests/payments/`, assign `@example/payments`. Otherwise, check for `generated`, `v2`, or `models` directories (in order) to determine the team. If none apply, default to `@example/core`.  

**Instance-Specific Guidance:**  
- The presence of `payments` immediately after `sdk/tests/` unambiguously triggers `@example/payments`.  
- Avoid conflating `v1` (a version directory) with `v2` (a condition) unless explicitly stated.
