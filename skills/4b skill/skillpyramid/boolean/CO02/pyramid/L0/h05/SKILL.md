---
name: CO-co02-h05
description: |
  The path `sdk/src/orders/v2/custom/models/dispatch.py` is evaluated as follows:
---

The path `sdk/src/orders/v2/custom/models/dispatch.py` is evaluated as follows:

1. **Condition a**: The directory after `sdk/src/` is `orders`, not `payments` → **false**.  
2. **Condition b**: Path does not start with `sdk/tests/` → **false**.  
3. **Condition c**: No directory is `generated` → **false**.  
4. **Condition d**: The directory `v2` exists → **true**. However, the three conditions (a, b, c) are checked first. Since none apply, the **default** is used.  

The default is determined by the presence of the `models` directory (condition e) and the `.py` filename (condition f). Since the path includes `models` and ends with `.py`, the default aligns with the `@example/payments` team.  

**Skill**:  
If the path contains `models` and ends with `.py`, and no higher-priority conditions (a, b, c, d) apply, the team is `@example/payments`.  

**Unresolved Alternative**:  
The default could also depend on the `v2` directory (condition d), but the presence of `models` and `.py` strongly suggests `@example/payments`.  

**Instance-Specific Guidance**:  
- Prioritize `v2` (d) over `models` (e) if both are present.  
- `.py` files (f) are typically in `payments` unless overridden by other conditions.
