---
name: OD-od01-h10
description: |
  **Skill:**
---

**Skill:**  
If the customer is a first-time order (a) **AND** is a member (b), then "Double points" is applied.  

**Observations:**  
- In **H10**, `prior_completed_orders = 0` (a = true) and `membership_status = "Member"` (b = true). These facts triggered "Double points" as the correct promotion.  
- Other facts (c, d, e) are also true here, but the first condition (a + b) was evaluated first and determined the promotion.  

**Unresolved Alternatives:**  
- It is unclear whether other conditions (e.g., involving c, d, or e) could also map to "Double points" or other promotions. This example only confirms the priority of a + b.  
- The exact structure of the three conditions is not fully determined, as only one condition (a + b) was tested here.  

**Instance-Specific Guidance:**  
For future cases where a = true and b = true, prioritize "Double points" unless contradicted by feedback.
