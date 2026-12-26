---
name: OD-od06-h10
description: |
  **Skill for Instance H10**
---

**Skill for Instance H10**  
If the order was placed on **Saturday or Sunday (f = true)**, the promotion is **Free shipping**, regardless of other conditions. This overrides all other potential promotions.  

**Evidence**:  
- The order was placed on **Saturday (f = true)**.  
- The submitted label "Double points" was **incorrect**, confirming that **Free shipping** (Condition 3) takes precedence over other conditions.  

**Unresolved Alternatives**:  
- The exact structure of the first two conditions (e.g., whether "a and b and c" maps to "Double points" or another label) remains unclear. However, **f = true** definitively triggers **Free shipping** in this case.  

**Future Guidance**:  
Prioritize checking **f (weekend)** first. If true, apply **Free shipping** immediately. Otherwise, evaluate other conditions.  

**Supporting Trajectory ID**: H10.
