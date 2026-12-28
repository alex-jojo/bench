---
name: OD-od07-h01
description: |
  **Skill:** If the customer is a member (b), the promotion is \"CNY 20 off\". Otherwise, check other conditions.
---

**Skill:** If the customer is a member (b), the promotion is "CNY 20 off". Otherwise, check other conditions.  

**Observations:**  
- The order has `b = true` (member) and `a = true` (first order), but the first condition (b) is evaluated first. Since `b` is true, the promotion is "CNY 20 off".  
- The three conditions use all six facts: `b` (Condition 1), `a` and `d` (Condition 2), and `c`, `e`, `f` (Condition 3).  
- The default ("No promotion") applies only if none of the conditions are true.  

**Unresolved Alternatives:**  
- If `b` is false, the promotion depends on other conditions (e.g., `a` and `d` for "Double points", or `c`, `e`, `f` for "Free shipping").  
- The example confirms that `b` being true directly triggers "CNY 20 off", but this may not always apply if `b` is false.  

**Instance-Specific Guidance:**  
- Prioritize checking `b` (member status) first.  
- If `b` is true, apply "CNY 20 off" regardless of other conditions.  
- If `b` is false, evaluate the remaining conditions in order.
