---
name: CO-co06-h09
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., condition **a** is true), assign the label `@example/payments`.  

**Observations from H09:**  
- The path `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts` satisfies condition **a** (directory immediately after `sdk/tests/` is `payments`).  
- The correct label was `@example/payments`, confirming that condition **a** maps to this team.  

**Unresolved Alternatives:**  
- Other conditions (e.g., paths involving `generated`, `v2`, or `models` directories) are not tested here but could affect team assignments in other cases.  
- The default label (if none of the conditions apply) remains unspecified in this example.  

**Guidance:**  
Prioritize condition **a** when evaluating paths under `sdk/src/` or `sdk/tests/`. Use the default only if no conditions apply.
