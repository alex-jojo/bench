---
name: OD-od06-h07
description: |
  **Skill:**
---

**Skill:**  
If the order was placed via the app **and** the merchandise subtotal is at least CNY 200, apply **"Free shipping"**.  

**Observations from H07:**  
- `order_channel` = "App" (fact **c** is true)  
- `merchandise_subtotal_cny_before_discounts_excluding_shipping` = 218 ≥ 200 (fact **d** is true)  
- These two facts likely trigger the first condition mapping to **"Free shipping"**.  

**Unresolved Alternatives:**  
- Other conditions (e.g., involving `order_day` or `product_brands`) remain untested in this case.  
- The exact structure of the three conditions and default is not fully determined, but this rule aligns with the feedback.  

**Instance-Specific Guidance:**  
Prioritize checking for **app + subtotal ≥ 200** first, as this combination directly maps to **"Free shipping"** in this instance.
