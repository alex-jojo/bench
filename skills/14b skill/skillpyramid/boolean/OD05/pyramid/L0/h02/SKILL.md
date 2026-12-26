---
name: OD-od05-h02
description: |
  **Skill:**
---

**Skill:**  
When the customer's first order (a = true), even if other conditions are unmet, the promotion "Double points" applies. This overrides the default "No promotion" because condition 1 (a) is true.  

**Observations:**  
- Only **a** is true (prior_completed_orders = 0).  
- All other facts (b–f) are false.  
- The incorrect submission of "No promotion" failed to recognize that **a alone** satisfies a condition (likely mapped to "Double points").  

**Unresolved Alternatives:**  
- The exact mapping of conditions to labels (e.g., which condition corresponds to "Double points") remains unclear without explicit rules.  
- Other conditions might involve combinations of facts not tested here (e.g., e + d for "Free shipping").  

**Instance-Specific Guidance:**  
Always check if **a** (first order) triggers a standalone promotion, even if other criteria (e.g., subtotal, membership) are unmet.
