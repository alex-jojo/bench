---
name: OD-od08-h14
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
If an order includes a store-brand item **and** the merchandise subtotal is at least CNY 200, apply **"Free shipping"**.  

**Observations from H14:**  
- **True facts:** `b` (Member), `d` (subtotal ≥ CNY 200), `e` (store-brand item).  
- **Applied label:** "Free shipping" (correct).  
- **Inference:** The combination of `d` and `e` likely triggered the promotion, as both are true here and the label matches.  

**Unresolved Alternatives:**  
- Other conditions (e.g., `b` + `d`, or `d` alone) might also map to "Free shipping," but this example does not rule them out.  
- The order channel (`c`) and day (`f`) are false here, so they are not part of the active condition.  

**Instance-Specific Guidance:**  
Prioritize checking for `d` (subtotal ≥ CNY 200) **and** `e` (store-brand item) first, as their co-occurrence in H14 directly led to "Free shipping."
