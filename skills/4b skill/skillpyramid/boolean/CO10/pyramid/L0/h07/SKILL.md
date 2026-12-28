---
name: CO-co10-h07
description: |
  The correct team for the file path `sdk/tests/payments/v2/custom/models/test_refund.py` is determined by evaluating the conditions in order:
---

The correct team for the file path `sdk/tests/payments/v2/custom/models/test_refund.py` is determined by evaluating the conditions in order:

1. **Condition a** is satisfied because the path starts with `sdk/tests/` and the immediate next directory is `payments`. This matches the rule that the directory immediately after `sdk/tests/` is `payments`, which maps to the team `@example/payments`.

2. The other conditions (b, c, d, e, f) are not relevant here since condition a is already true. The filename ends with `.py` (condition f), but this is only the default if none of the earlier conditions apply.

**Skill Induction**:  
The path `sdk/tests/payments/...` unambiguously satisfies condition a, directly mapping to `@example/payments`. The submitted label `@example/sdk-tooling` is incorrect, as the team is determined by the `payments` directory in the path. This confirms that **paths starting with `sdk/tests/payments/` always map to `@example/payments`** when condition a is met.  

**Instance-Specific Guidance**:  
- If the path starts with `sdk/tests/payments/`, the team is always `@example/payments`.  
- The presence of `v2` or `models` in deeper directories does not override condition a.  
- The filename ending in `.py` (condition f) is only the default when no other conditions apply.  

**Unresolved Alternatives**:  
No other team (e.g., `@example/core` or `@example/quality`) is supported by the path in this case. The conditions explicitly prioritize `payments` when applicable.
