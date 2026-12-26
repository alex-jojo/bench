---
name: CO-co02-h12
description: |
  Provisional Skill for Path-to-Team Mapping
---

### Provisional Skill for Path-to-Team Mapping

**Observation:**  
For the path `sdk/src/orders/v2/custom/codecs/dispatch_codec.ts`, the correct label is `@example/payments`. This path does **not** satisfy condition `a` (the directory after `sdk/src/` is not `payments`), nor does it start with `sdk/tests/` (condition `b` is false). However, it contains the directory component `v2` (condition `d` is true), and the file is not `.py` (condition `f` is false). Despite this, the label `@example/payments` was confirmed correct.

**Inference:**  
This suggests that **paths containing `v2` in any directory (condition `d`) and not explicitly under `payments` (condition `a` false)** are still mapped to `@example/payments`. This overrides the default fallback logic, implying that **`d` alone is sufficient to assign `@example/payments`** in this instance.

**Unresolved Alternatives:**  
- The presence of `v2` may be a proxy for `payments`-related tooling, but this is not explicitly stated in the rules.  
- Other conditions (e.g., `c` or `e`) are not tested in this case and could override this behavior in other scenarios.  

**Instance-Specific Guidance:**  
- If a path contains `v2` (condition `d` is true), **prioritize `@example/payments`** even if it does not fall under `payments/`.  
- Verify whether `v2` is a reliable indicator for `@example/payments` or if this is an exception.  

**Supporting Trajectory ID:**  
- `H12` (confirmed correct label `@example/payments` for path with `v2` but not under `payments/`).
