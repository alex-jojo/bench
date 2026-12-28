---
name: OD-od12-h17
description: |
  **Skill:** If the customer is a first order (a), the promotion is \"Double points\". However, other conditions (e.g., membership, app usage, subtotal, store-brand items, or weekend orders) may also apply if a is false. The first true condition in the sequence determines the promotion.
---

**Skill:** If the customer is a first order (a), the promotion is "Double points". However, other conditions (e.g., membership, app usage, subtotal, store-brand items, or weekend orders) may also apply if a is false. The first true condition in the sequence determines the promotion.  

**Unresolved Alternative:** The first condition could also involve combinations like (c and d) or (e and f), but in this case, a was the first true condition.  

**Instance-Specific Guidance:** Check the first order status (a) first. If true, apply "Double points". Otherwise, evaluate subsequent conditions.  

**Note:** This example confirms that "Double points" is valid when a is true, but other scenarios may require different conditions.
