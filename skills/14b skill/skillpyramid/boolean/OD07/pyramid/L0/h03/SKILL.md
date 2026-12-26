---
name: OD-od07-h03
description: |
  **Skill:**
---

**Skill:**  
For orders with `prior_completed_orders = 0` (a), `membership_status = "Member"` (b), and `product_brands = "Includes a store-brand item"` (e), but **order_channel = "Website"** (¬c) and **merchandise_subtotal_cny_before_discounts_excluding_shipping < 200** (¬d), the promotion **"Double points"** is **not applicable**. The correct label depends on whether the conditions requiring `c` (app placement) or `d` (subtotal ≥200) are met. Trajectory H03 confirms that **"Double points"** is invalid here due to ¬c and ¬d.  

**Unresolved alternatives:**  
- Could a condition like `(a AND b AND f)` (first order, member, weekend) trigger "Double points"?  
- Could `(e AND f)` (store-brand item + weekend) trigger a different promotion?  

**Instance-specific guidance:**  
Prioritize conditions involving `c` (app) or `d` (subtotal ≥200) first. If unmet, check for combinations of `a`, `b`, `e`, `f` in order. If all fail, default to "No promotion".
