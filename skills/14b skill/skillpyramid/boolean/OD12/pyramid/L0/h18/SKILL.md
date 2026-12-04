---
name: OD-od12-h18
description: |
  **Skill for Instance H18**
---

**Skill for Instance H18**  
- **Observations**: When `a` (first order) and `d` (subtotal ≥ CNY 200) are both true, the promotion "CNY 20 off" is applied.  
- **Established Rule**: The first condition likely checks for `a AND d` → "CNY 20 off".  
- **Untested Possibilities**: Other conditions (e.g., `c AND f` for "Free shipping" or `e AND b` for "Double points") may override this if evaluated earlier, but they are not triggered here.  
- **Instance-Specific Guidance**: Prioritize checking if `a` and `d` are true first. If so, apply "CNY 20 off".  
- **Unresolved Alternatives**: Cannot confirm if `d` alone (without `a`) would also trigger this promotion, as this case only tests the combination of `a` and `d`.  

**Cited Trajectory**: H18 (correct submission: "CNY 20 off").
