---
name: OD-od09-h08
description: |
  **Skill:**
---

**Skill:**  
[reuse skill: cny-20-off-first-condition | when: a is true, c is true, and d is true and evaluated first in the sequence | provides: "CNY 20 off" promotion]  
If the customer is a "Member" (b) and placed the order through the app (c), then the promotion is "CNY 20 off". This applies when the first condition (a) is false, and the second condition (b and c) is true. The remaining facts (d, e, f) are used in the third condition but are not met in this case.  

**Unresolved Alternatives:**  
- The third condition (d, e, f) could also trigger "Free shipping" if the subtotal is ≥200 (d) and the order is on Saturday/Sunday (f), but since e (store-brand item) is false, it is not applicable here.  
- The default "No promotion" would only apply if all three conditions are false, which is not the case here.  

**Instance-Specific Guidance:**  
- Verify that the conditions for "CNY 20 off" (a, c, d) are explicitly checked after the shared skill's condition.  
- Ensure all six facts are distributed across the three conditions to avoid conflicts.
