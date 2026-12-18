---
name: OD-od03-h07
description: |
  **Skill:**
---

**Skill:**  
When a customer has no prior orders (`a = true`) and placed the order via the app (`c = true`), the promotion is not necessarily "Double points." The correct promotion depends on other conditions (e.g., `d`, `e`, or `f`), which were unmet in this case. The default "No promotion" applies only if all three conditions are false, but here, `a` and `c` triggered a condition that maps to a different promotion (e.g., "CNY 20 off" or "Free shipping").  

**Unresolved Alternative:**  
The example rules out "Double points" for `a = true` and `c = true`, but the exact mapping of conditions to promotions remains unclear. Further observations are needed to confirm whether `a` and `c` independently or jointly determine promotions.  

**Guidance:**  
In cases where `a` and `c` are true, prioritize evaluating other conditions (`d`, `e`, `f`) before defaulting to "No promotion." This instance highlights that "Double points" may not always apply to new app users.
