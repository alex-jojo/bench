---
name: CO-co04-h15
description: |
  The file path `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py` satisfies **condition a** (the directory immediately after `sdk/tests/` is `payments`). This directly maps to the team `@example/payments`.
---

The file path `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py` satisfies **condition a** (the directory immediately after `sdk/tests/` is `payments`). This directly maps to the team `@example/payments`. 

**Skill Induction:**  
The path starts with `sdk/tests/` and contains a `payments` directory immediately after, satisfying condition a. This consistently assigns the team `@example/payments` when the path includes `payments` as a sibling directory to `sdk/tests/`. 

**Unresolved Alternatives:**  
If the path had `generated/` or `models/` in the directory structure, condition c or e might apply, but in this case, condition a takes precedence. The presence of `v1` (condition d) or `custom` (no condition) does not override condition a. 

**Instance-Specific Guidance:**  
Check if the directory after `sdk/tests/` is `payments` for condition a. If true, assign `@example/payments`. Otherwise, evaluate other conditions.
