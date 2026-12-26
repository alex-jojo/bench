---
name: CO-co06-h11
description: |
  Skill for Future Cases
---

### Skill for Future Cases

**Rule:**  
If the path starts with `sdk/tests/`, assign to **`@example/quality`**.  
Otherwise, if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to **`@example/payments`**.  
Otherwise, if any directory component is `generated`, `v2`, or `models` and the filename ends with `.py`, assign to **`@example/sdk-tooling`**.  
Default to **`@example/core`**.

**Supporting Trajectory ID:** H11  
**Observation:**  
The path `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py` starts with `sdk/tests/`, satisfying the first condition. The submitted label `@example/payments` was incorrect, confirming that paths starting with `sdk/tests/` map to `@example/quality` instead of `@example/payments`.  

**Unresolved Alternatives:**  
- No evidence yet determines whether `sdk/src/payments/...` maps to `@example/payments` or another label.  
- The interaction between `generated`, `v2`, or `models` directories and `.py` files (for `@example/sdk-tooling`) remains untested.
