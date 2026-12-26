---
name: CO-co05-h07
description: |
  Provisional Skill for Path-to-Team Mapping
---

### Provisional Skill for Path-to-Team Mapping

**Observation:**  
For the path `sdk/src/payments/v2/custom/models/refund.py`, the correct label was `@example/sdk-tooling`. This path satisfies:  
- **a**: `sdk/src/payments/` is present.  
- **d**: `v2` is a directory component.  
- **e**: `models` is a directory component.  
- **f**: Filename ends with `.py`.  

**Condition Logic (tested):**  
1. **If `a` AND `b`** (i.e., `sdk/src/payments/` **and** path starts with `sdk/tests/`) → `@example/payments`.  
2. **If `c` OR `d`** (i.e., `generated` or `v2` in any directory) → `@example/sdk-tooling`.  
3. **If `e` AND `f`** (i.e., `models` in any directory **and** `.py` filename) → `@example/quality`.  
4. **Default**: `@example/core`.  

**Key Inference:**  
- The presence of **`v2`** (d) in the path **overrides** the `payments` module (a) and triggers the `@example/sdk-tooling` label.  
- This suggests that **`v2`** and **`generated`** (c) are strong indicators of `sdk-tooling` ownership, even if the path is nested under `payments`.  

**Unresolved Alternatives:**  
- Could **`models`** (e) alone (without `v2` or `generated`) map to `@example/quality`? The example does not test this scenario.  
- What if a path has both `v2` (d) and `models` (e)? The first true condition (d) would still apply, but this needs validation.  

**Future Guidance:**  
- Prioritize `c` (generated) or `d` (v2) in the path to assign to `@example/sdk-tooling`.  
- Reserve `@example/payments` for paths under `sdk/src/payments/` **without** `v2` or `generated`.  
- Use `@example/quality` only when `models` and `.py` are present **and** no higher-priority conditions are met.  

**Supporting Trajectory ID:** H07.
