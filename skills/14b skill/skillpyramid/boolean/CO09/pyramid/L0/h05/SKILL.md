---
name: CO-co09-h05
description: |
  Provisional Skill for Team Assignment
---

### Provisional Skill for Team Assignment

**Observation from Trajectory H05:**  
The path `sdk/src/orders/v2/custom/codecs/dispatch_codec.py` contains the directory `v2` (satisfying condition **d**). The submitted label `@example/payments` was incorrect, ruling out condition **a** (which requires `payments` as the immediate directory after `sdk/src/` or `sdk/tests/`). This implies that **paths containing `v2` at any depth are assigned to `@example/sdk-tooling`**.

**Key Rules Established:**  
1. **If any directory component is `v2`** → Assign to `@example/sdk-tooling`.  
2. **If the immediate directory after `sdk/src/` or `sdk/tests/` is `payments`** → Assign to `@example/payments`.  
3. **If any directory component is `models`** → Assign to `@example/core`.  
4. **Default** → Assign to `@example/quality` (if none of the above apply).  

**Unresolved Alternatives:**  
- The exact priority of conditions (e.g., whether `models` overrides `v2`) is not tested in this trajectory.  
- No evidence yet confirms whether `generated` (condition **c**) affects team assignment.  

**Instance-Specific Guidance:**  
- Prioritize `v2` → `@example/sdk-tooling` over other conditions.  
- Avoid assuming `payments` ownership unless the immediate post-`sdk/src/` directory is `payments`.  

**Example:**  
- `sdk/src/payments/...` → `@example/payments`  
- `sdk/src/.../v2/...` → `@example/sdk-tooling`  
- `sdk/src/.../models/...` → `@example/core`  
- Default otherwise → `@example/quality`
