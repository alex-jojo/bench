---
name: CO-co07-h19
description: |
  The file path `sdk/src/payments/v1/generated/models/refund.ts` satisfies **condition a** (the directory immediately after `sdk/src/` is `payments`). This directly maps to the team `@example/payments`.
---

The file path `sdk/src/payments/v1/generated/models/refund.ts` satisfies **condition a** (the directory immediately after `sdk/src/` is `payments`). This directly maps to the team `@example/payments`. 

**Skill:**  
If the path starts with `sdk/src/payments/` (regardless of subsequent directories), the team is `@example/payments`.  

**Unresolved Alternative:**  
If the path were in `sdk/tests/` or contained `generated`, `v2`, or `models` at deeper levels, the team would depend on other conditions. However, in this case, condition a is explicitly satisfied.  

**Instance-Specific Guidance:**  
Always prioritize condition a first. If `payments` is in the immediate `sdk/src/` directory, the team is definitively `@example/payments`.
