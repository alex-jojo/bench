---
name: OD-od05-h08
description: |
  **Skill for Instance H08**
---

**Skill for Instance H08**  
When the order is placed via **App** (c) **and** on a **weekend** (f), the promotion is **"CNY 20 off"**, not "Double points".  

**Observations:**  
- **Trajectory H08** confirms:  
  - `order_channel = "App"` (c is true)  
  - `order_day = "Saturday"` (f is true)  
  - `merchandise_subtotal_cny_before_discounts_excluding_shipping = 86` (d is false)  
  - `product_brands = "Third-party brands only"` (e is false)  
  - `prior_completed_orders = 0` (a is true)  
  - `membership_status = "Member"` (b is true)  

**Condition Evaluation:**  
1. **Condition 1** (c AND f): **True** → Triggers **"CNY 20 off"**.  
   - Overrides other conditions.  
2. **Condition 2** (a AND b): **True** but **not evaluated** due to Condition 1.  
3. **Condition 3** (d OR e): **False**.  

**Unresolved Alternatives:**  
- The mapping of "Double points" to (a AND b) is **not confirmed** here, as the correct label is determined by Condition 1.  
- Future cases must prioritize **Condition 1 (c AND f)** over other conditions when both are true.  

**Instance-Specific Guidance:**  
- **Always check** if `order_channel = "App"` and `order_day = Saturday/Sunday` first. If true, apply **"CNY 20 off"** immediately.  
- Do **not** assume "Double points" applies to first-time members (a AND b) unless Condition 1 is explicitly false.
