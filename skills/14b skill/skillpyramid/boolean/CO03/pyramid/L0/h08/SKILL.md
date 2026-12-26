---
name: CO-co03-h08
description: |
  Provisional Skill for File Ownership Assignment
---

### Provisional Skill for File Ownership Assignment

**Observation:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the file is owned by **@example/payments**. This is confirmed by trajectory **H08**, where the path `sdk/src/payments/v1/generated/models/refund.py` was correctly labeled as `@example/payments`.

**Rule:**  
- **Condition:** The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.  
- **Action:** Assign **@example/payments**.  

**Unresolved Alternatives:**  
- Other conditions (e.g., paths starting with `sdk/tests/` or containing `generated`, `models`, or `.py` files) may map to other teams like `@example/quality` or `@example/sdk-tooling`, but this example does not test them.  
- The default label `@example/core` applies only if none of the conditions are met.  

**Guidance:**  
Prioritize checking for `payments` immediately after `sdk/src/` or `sdk/tests/` first. If unmet, evaluate other conditions in order.
