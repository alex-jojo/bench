---
name: CO-co08-h19
description: |
  **Provisional Skill for Path Interpretation**
---

**Provisional Skill for Path Interpretation**  
If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition **a**), assign `@example/payments`. This takes precedence over other conditions.  

**Evidence from Trajectory H19**:  
- Path: `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py`  
- Condition **a** is true (directory after `sdk/tests/` is `payments`).  
- Submitted label `@example/core` was incorrect, confirming that **a** maps to `@example/payments`.  

**Unresolved Alternatives**:  
- The presence of `generated`, `v2`, and `.py` (conditions **c, d, f**) might suggest other teams, but **a** overrides them.  
- No evidence yet for how `@example/quality` or `@example/sdk-tooling` are triggered.  

**Instance-Specific Guidance**:  
Prioritize condition **a** (payments directory) for ownership. Only evaluate other conditions if **a** is false.
