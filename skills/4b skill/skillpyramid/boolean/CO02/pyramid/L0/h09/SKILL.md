---
name: CO-co02-h09
description: |
  The file path `sdk/src/payments/v2/generated/models/refund.py` satisfies condition **a** (the directory immediately after `sdk/src/` is `payments`). According to the rules, this directly maps to the team `@example/payments`. The presence of `v2`, `generated`, and `models` in the path (conditions **d**, **c**, and **e**) does not override **a** since conditions are evaluated in order. The filename ending in `.py` (condition **f**) is irrelevant here. The submitted label `@example/core` is incorrect, confirming the correct team is `@example/payments`.
---

The file path `sdk/src/payments/v2/generated/models/refund.py` satisfies condition **a** (the directory immediately after `sdk/src/` is `payments`). According to the rules, this directly maps to the team `@example/payments`. The presence of `v2`, `generated`, and `models` in the path (conditions **d**, **c**, and **e**) does not override **a** since conditions are evaluated in order. The filename ending in `.py` (condition **f**) is irrelevant here. The submitted label `@example/core` is incorrect, confirming the correct team is `@example/payments`.

**Skill:**  
If the path starts with `sdk/src/payments/`, the team is `@example/payments`. This overrides other conditions (e.g., `v2`, `generated`, `models`, `.py`).  
**Unresolved Alternative:**  
If the path contains `sdk/tests/` (condition **b**) or other conflicting conditions, the team would be `@example/quality` or `@example/core` depending on the final evaluation.
