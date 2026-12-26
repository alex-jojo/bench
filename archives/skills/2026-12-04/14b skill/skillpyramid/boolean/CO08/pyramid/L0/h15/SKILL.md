---
name: CO-co08-h15
description: |
  Skill for Future Cases
---

### Skill for Future Cases
**When the path starts with `sdk/tests/` (condition b is true), assign the label `@example/quality`, not `@example/core`.**

**Observations from H15:**
- The path `sdk/tests/orders/v2/custom/models/test_dispatch.py` satisfies condition **b** (starts with `sdk/tests/`).
- Conditions **d** (contains `v2`) and **e** (contains `models`) are also true, but they are evaluated **after** condition **b**.
- The submitted label `@example/core` was incorrect because **b** (test paths) maps to `@example/quality`, not the default `@example/core`.

**Unresolved Alternative:**  
If a test path contains `generated` (condition **c**) or `payments` (condition **a**), those would override **b**. However, in this case, **b** was the first true condition.

**Supporting Trajectory ID:** H15.
