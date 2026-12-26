---
name: OD-od10-h12
description: |
  **Skill for Instance H12**
---

**Skill for Instance H12**  
If the customer's first order (`a = true`), the promotion is **"Double points"** regardless of other factors. This overrides the default "No promotion" and other conditions.  

**Evidence**:  
- `a = true` (prior orders = 0).  
- Feedback confirms "No promotion" is incorrect, so a condition involving `a` must trigger a promotion.  
- Other facts (`b`, `d`, `e`, `f`) are irrelevant here, as they don’t align with the correct label.  

**Unresolved Alternatives**:  
- The exact structure of the three conditions is unclear, but `a` alone suffices to trigger a promotion.  
- Other conditions (e.g., `b` and `c`) might apply in different cases but are not needed here.  

**Future Guidance**:  
Prioritize `a` (first order) as a standalone trigger for "Double points." Do not assume the default unless all conditions are explicitly false.
