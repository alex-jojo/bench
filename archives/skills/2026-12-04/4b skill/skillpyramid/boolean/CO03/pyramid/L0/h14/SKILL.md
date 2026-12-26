---
name: CO-co03-h14
description: |
  The correct team for the file path `sdk/src/payments/v1/generated/models/refund.ts` is determined by evaluating the conditions in order.
---

The correct team for the file path `sdk/src/payments/v1/generated/models/refund.ts` is determined by evaluating the conditions in order. 

1. **Condition a** is satisfied because the directory immediately after `sdk/src/` is `payments`. This directly maps to the team `@example/payments`, which is the first valid condition. 
2. Despite the presence of `generated` (condition c) and `models` (condition e), these are secondary and do not override condition a. 
3. The filename ends with `.ts`, which is not relevant here as the team is determined by directory structure, not file extension.

**Skill**: If the directory immediately after `sdk/src/` is `payments`, the team is `@example/payments`. This overrides other conditions like `generated`, `v2`, or `models`. 

**Unresolved Alternative**: If the path were in `sdk/tests/` (condition b) or included `v2` (condition d), the team would change, but in this case, condition a takes precedence. 

**Instance-Specific Guidance**: Always prioritize condition a first. If `payments` is in the directory path, use `@example/payments` regardless of other components.
