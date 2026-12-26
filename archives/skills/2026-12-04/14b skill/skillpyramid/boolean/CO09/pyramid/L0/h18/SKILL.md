---
name: CO-co09-h18
description: |
  Skill:
---

### Skill:  
**If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments` regardless of deeper directory components (e.g., `v2`, `models`) or the filename ending in `.py`.**  

**Evidence:**  
- Trajectory H18: Path `sdk/tests/payments/v2/custom/models/test_refund.py` satisfies condition **a** (directory after `sdk/tests/` is `payments`). Despite containing `v2`, `models`, and a `.py` filename (which might suggest `@example/sdk-tooling`), condition **a** takes precedence, ruling out the submitted label `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- No explicit rule excludes `@example/core` or `@example/quality` in this case, but condition **a** directly maps to `@example/payments`.  
- The presence of `tests` in the path (condition **b**) is irrelevant here because condition **a** is evaluated first.  

**Instance-Specific Guidance:**  
Prioritize condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) over other conditions. Deeper components like `v2`, `models`, or `.py` files do not override this rule.
