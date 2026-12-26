---
name: OD-od12-h15
description: |
  **Provisional Skill (Instance-Specific Guidance):**
---

**Provisional Skill (Instance-Specific Guidance):**  
If the order is placed via the app (c) **and** the merchandise subtotal is ≥ CNY 200 (d), then "Free shipping" applies.  

**Evidence from H15:**  
- `order_channel` = "App" → **c is true**.  
- `merchandise_subtotal_cny_before_discounts_excluding_shipping` = 218 → **d is true**.  
- Other facts (a, b, e, f) are false, ruling out other conditions.  

**Unresolved Alternatives:**  
- No evidence confirms whether other combinations (e.g., `e AND f` for "CNY 20 off") are valid in this instance.  
- The default "No promotion" remains untested here.  

**Future Cases:**  
Prioritize checking `c AND d` first for "Free shipping." If false, evaluate other conditions sequentially.
