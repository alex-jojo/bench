---
name: OD-od09-h19
description: |
  **Skill Induction for Instance H19**
---

**Skill Induction for Instance H19**  
**Observation**: When the merchandise subtotal is ≥ CNY 200 (`d` is true), and no higher-priority conditions apply, the promotion is "Double points".  

**Supporting Evidence**:  
- In H19, only `d` (subtotal ≥ 200) is true. The submitted label "Double points" was confirmed correct, implying that `d` alone triggered this promotion.  
- Other facts (`a`, `b`, `c`, `e`, `f`) are false, ruling out conditions that might involve them.  

**Unresolved Alternatives**:  
- The exact priority of conditions (e.g., whether `d` is Condition 1) is inferred but not explicitly confirmed.  
- No evidence yet rules out other combinations (e.g., `d` AND `e` might trigger a different promotion).  

**Instance-Specific Guidance**:  
- If `d` is true and no higher-priority conditions are met, apply "Double points".  
- Verify if other conditions (e.g., `e` or `f`) might override this in future cases.  

**Trajectory IDs**: H19 (correct submission).
