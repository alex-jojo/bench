---
name: OD-od03-h19
description: |
  **Skill:**
---

**Skill:**  
If the order is placed via the app **AND** includes a store-brand item, apply **Free shipping**.  

**Observations from H19:**  
- Confirmed: `c` (App) and `e` (store-brand item) are true → triggers "Free shipping".  
- Ruled out: `d` (subtotal < 200) and `f` (weekday) prevent other promotions.  
- Unrelated: `a` (first order) and `b` (non-Member) do not conflict with this rule.  

**Unresolved Alternatives:**  
- No evidence yet for other combinations (e.g., `a` + `d` for "CNY 20 off").  
- Default "No promotion" remains untested in this instance.  

**Instance-Specific Guidance:**  
Prioritize conditions involving `c` and `e` first. If both are true, select "Free shipping" immediately.
