---
name: CO-co08-h10
description: |
  The correct team for the file path `sdk/tests/payments/v1/custom/models/test_refund.py` is determined by evaluating the conditions in order.
---

The correct team for the file path `sdk/tests/payments/v1/custom/models/test_refund.py` is determined by evaluating the conditions in order. 

1. **Condition a** is satisfied because the directory immediately after `sdk/tests/` is `payments`. This directly maps to the `@example/payments` team. 
2. The other conditions (b, c, d, e, f) are not relevant here since condition a takes precedence. 

**Skill**: The file path's directory structure after `sdk/tests/` being `payments` unambiguously assigns the team to `@example/payments`. 

**Unresolved Alternative**: If the path had no `payments` directory immediately after `sdk/tests/` but contained `models` or `v2`, the team would shift to `@example/sdk-tooling` or `@example/core`, but this case is resolved by condition a. 

**Instance-Specific Guidance**: Always prioritize condition a when the path starts with `sdk/tests/` and includes `payments` as an immediate directory.
