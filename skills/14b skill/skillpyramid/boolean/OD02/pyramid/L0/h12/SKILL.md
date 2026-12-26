---
name: OD-od02-h12
description: |
  **Skill:**
---

**Skill:**  
If the order includes a store-brand item **and** was placed on a weekend (Saturday/Sunday), apply **"Free shipping"**.  

**Observations from H12:**  
- `e` (store-brand item) and `f` (Saturday) are both **true**, triggering the promotion.  
- Other conditions (e.g., `a` and `c` for first-order/app, or `d` for subtotal ≥ CNY 200) are **false** here.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `e AND f` always maps to "Free shipping" or if other combinations (e.g., `c AND d`) might also trigger it.  
- The default ("No promotion") remains untested in this case.  

**Instance-Specific Guidance:**  
Prioritize checking for `e` and `f` first, as their combination directly activates "Free shipping" in this case.
