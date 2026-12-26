---
name: OD-od05-h17
description: |
  Skill for Future Cases
---

### Skill for Future Cases

**Observation**: When a customer is a *Member* (b) and the merchandise subtotal is ≥ CNY 200 (d), the promotion applied is **"Double points"**, not **"CNY 20 off"**. This contradicts the incorrect submission in **H17**, where "CNY 20 off" was chosen but ruled out.

**Supporting Evidence**:  
- **H17** input confirms:  
  - `membership_status: "Member"` (b = true)  
  - `merchandise_subtotal_cny_before_discounts_excluding_shipping: 218` (d = true)  
  - `order_channel: "App"` (c = true)  
  - `product_brands: "Third-party brands only"` (e = false)  
  - `order_day: "Wednesday"` (f = false)  
  - `prior_completed_orders: 2` (a = false)  

- The conditions must use **each fact exactly once** across the three conditions.  
- If **Condition 1** is `(b AND d)` (Member + subtotal ≥ 200), it is **true** in H17 and would map to **"Double points"**.  
- The user’s submission of **"CNY 20 off"** was incorrect, confirming that **Condition 1** does not map to that label.  

**Unresolved Alternatives**:  
- Other conditions (e.g., `c AND d` for "Free shipping") are not tested in H17 and remain plausible in other cases.  
- The exact mapping of conditions to labels is not fully determined by H17 alone.  

**Guidance**:  
- Prioritize **(b AND d)** as a high-priority condition for "Double points" when applicable.  
- Avoid assuming "CNY 20 off" applies to Member + subtotal ≥ 200 without further validation.
