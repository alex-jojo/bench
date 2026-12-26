---
name: OD-od07-h19
description: |
  **Skill:**
---

**Skill:**  
If the merchandise subtotal is ≥ CNY 200 (`d`), **Free shipping** applies. This overrides the default "No promotion" even if other conditions (e.g., weekend order `f`) are also true.  

**Observations from H19:**  
- `d` (CNY 218) is true, triggering **Free shipping**.  
- `f` (Saturday) is true but irrelevant if `d` is already met.  
- `e` (store-brand item) is false, ruling out promotions tied to store-brand items.  

**Unresolved Alternatives:**  
- The exact conditions for "Double points" or "CNY 20 off" are not confirmed here, but `d` alone is sufficient for **Free shipping**.  

**Instance-Specific Guidance:**  
Prioritize `d` (subtotal ≥ CNY 200) first, as it directly maps to **Free shipping**. Do not default to "No promotion" if `d` is met.
