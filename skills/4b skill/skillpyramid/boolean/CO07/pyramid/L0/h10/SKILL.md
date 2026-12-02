---
name: CO-co07-h10
description: |
  The file path `sdk/tests/payments/v2/generated/models/test_refund.py` satisfies **condition a** (the directory after `sdk/tests/` is `payments`), which directly maps to the team `@example/payments`. The submission of `@example/core` was incorrect, confirming that the correct team is `@example/payments`.
---

The file path `sdk/tests/payments/v2/generated/models/test_refund.py` satisfies **condition a** (the directory after `sdk/tests/` is `payments`), which directly maps to the team `@example/payments`. The submission of `@example/core` was incorrect, confirming that the correct team is `@example/payments`.

**Skill:**  
If the path starts with `sdk/tests/` and the next directory is `payments`, the team is `@example/payments`.  

**Unresolved Alternative:**  
If the path starts with `sdk/tests/` but the next directory is not `payments`, further checks for `generated`, `v2`, or `models` directories may apply, but this case is resolved by condition a.  

**Instance-Specific Guidance:**  
Always prioritize condition a (payments directory) when the path begins with `sdk/tests/`.
