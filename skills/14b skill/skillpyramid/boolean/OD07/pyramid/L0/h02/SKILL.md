---
name: OD-od07-h02
description: |
  **Skill for Instance H02**
---

**Skill for Instance H02**  
Observations establish that only fact **d** (subtotal ≥ CNY 200) is true. The submitted label "No promotion" is incorrect, so one of the three conditions must apply. Since **d** is true, the promotion likely depends on this fact. Possible untested conditions:  
- **Condition 1**: `d` → "Free shipping" (common for subtotal thresholds).  
- **Condition 2**: `d AND e` → "CNY 20 off" (but **e** is false here).  
- **Condition 3**: `c OR f` → "Double points" (but **c** and **f** are false).  

**Evidence rules out** conditions requiring **e**, **c**, or **f**. The most plausible active condition is **d** alone, mapping to "Free shipping".  

**Guidance**: For future cases, if **d** is true and no other facts are met, prioritize "Free shipping" over "No promotion". Unresolved alternatives: Could **d** trigger "CNY 20 off" instead? (Trajectory H02 does not clarify.)  

**Provisional Skill**:  
If the merchandise subtotal is ≥ CNY 200 and no other conditions apply, apply "Free shipping".
