---
name: OD-od04-h02
description: |
  **Skill:**
---

**Skill:**  
If the customer's first order (a) and merchandise subtotal is at least CNY 200 (d), apply **"CNY 20 off"**. This is supported by trajectory **H02**, where `prior_completed_orders = 0` (a) and `merchandise_subtotal_cny_before_discounts_excluding_shipping = 218` (d) were true, and the correct label was **"CNY 20 off"**.  

**Unresolved Alternatives:**  
- Other conditions (e.g., `b AND c` for "Double points" or `e OR f` for "Free shipping") remain untested in this case, as `membership_status = "Regular customer"` (b is false), `order_channel = "Website"` (c is false), and `product_brands = "Third-party brands only"` (e is false), `order_day = "Wednesday"` (f is false).  
- The exact structure of the three conditions is not fully determined by this single example.  

**Instance-Specific Guidance:**  
Prioritize checking for `a AND d` (first order + subtotal ≥ CNY 200) to apply **"CNY 20 off"**. If false, evaluate other conditions sequentially.
