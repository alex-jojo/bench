---
name: OD-od09-h08
description: |
  **Skill for Instance H08**
---

**Skill for Instance H08**  
When the merchandise subtotal is at least CNY 200 **and** the order was placed on a weekend (Saturday/Sunday), the promotion applied is **"CNY 20 off"**.  

**Supporting Observations**  
- Trajectory H08 confirms this: `d` (subtotal ≥ 200) and `f` (Saturday) are both true, and the correct label was "CNY 20 off".  
- Other facts (`b`, `c`, `e`) are not part of this condition, as each fact is used exactly once across the three conditions.  

**Unresolved Alternatives**  
- The exact grouping of facts into the three conditions is unknown. For example, `b` (Member) and `c` (App) might map to another promotion (e.g., "Double points"), but this remains untested in this case.  
- The default promotion ("No promotion") is only used if none of the three conditions are met.  

**Future Guidance**  
For orders with `d` and `f` true, apply **"CNY 20 off"**. For other combinations, evaluate the remaining conditions based on fact groupings.
