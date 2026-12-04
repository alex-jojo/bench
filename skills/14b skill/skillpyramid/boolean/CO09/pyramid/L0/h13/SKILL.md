---
name: CO-co09-h13
description: |
  Skill:
---

### Skill:  
If the path starts with `sdk/src/payments` or `sdk/tests/payments` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`), assign **@example/payments**. This takes precedence over other conditions like `generated`, `v2`, or `models` appearing deeper in the path.  

**Evidence**:  
- Trajectory H13 confirms this rule: `sdk/src/payments/v1/generated/models/refund.py` → `@example/payments` (correct).  
- Condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) is the sole determinant here, overriding other potential matches.  

**Unresolved alternatives**:  
- Could other paths with `generated` or `models` (e.g., `sdk/src/other/generated/models/...`) ever belong to @example/payments? Not ruled out by this example.  
- No evidence yet to distinguish between `sdk/src/payments/...` and `sdk/tests/payments/...` for team assignment.
