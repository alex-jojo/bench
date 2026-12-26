---
name: OD-od12-h04
description: |
  **Skill:**
---

**Skill:**  
When a customer has their first order (a) and the merchandise subtotal is at least CNY 200 (d), the promotion "CNY 20 off" applies. This is supported by trajectory H04, where `prior_completed_orders = 0` (a = true) and `merchandise_subtotal_cny_before_discounts_excluding_shipping = 218` (d = true). Other facts (e.g., membership status, order channel) are not required for this condition.  

**Unresolved Alternatives:**  
- It is unclear whether membership status (b) or other facts (c, e, f) are used in other conditions.  
- The exact structure of the three conditions remains partially unknown, as only one condition (a AND d) has been confirmed here.
