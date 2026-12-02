---
name: CO-co08-h17
description: |
  The file path `sdk/tests/payments/v2/custom/models/test_refund.py` satisfies condition **a**: the directory immediately after `sdk/tests/` is exactly `payments`. This directly maps to the team `@example/payments`.
---

The file path `sdk/tests/payments/v2/custom/models/test_refund.py` satisfies condition **a**: the directory immediately after `sdk/tests/` is exactly `payments`. This directly maps to the team `@example/payments`. 

**Skill Induction**:  
The path starts with `sdk/tests/` (condition **b**), but condition **a** takes precedence because it is checked first. Since the directory after `sdk/tests/` is `payments`, the team is determined by **a**. No other conditions (e.g., `generated`, `v2`, or `models` directories) override this in this case. The filename ending in `.py` (condition **f**) is irrelevant for team assignment here. 

**Unresolved Alternatives**:  
If the path had a `generated` or `models` directory at a deeper level, condition **c** or **e** might apply, but in this case, **a** is the first valid condition. 

**Instance-Specific Guidance**:  
Always prioritize condition **a** when the path starts with `sdk/tests/payments/`. If the directory after `sdk/tests/` is `payments`, the team is `@example/payments`.
