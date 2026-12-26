---
name: OD-od12-h15
description: |
  **Skill:**
---

**Skill:**  
If the order was placed via the app **and** the merchandise subtotal is at least CNY 200, apply **Free shipping**.  

**Observations from H15:**  
- `c` (app) and `d` (subtotal ≥ 200) are both **true**, triggering "Free shipping."  
- `e` (store-brand item) is **false** (third-party brands), so conditions involving `e` are irrelevant here.  
- `a` (first order) and `b` (Member) are **false** (prior orders = 2, status = Regular customer).  

**Unresolved Alternatives:**  
- Other conditions (e.g., involving `e` or `f`) may apply in different cases but are not tested here.  
- The exact structure of the three ordered conditions remains partially unknown.  

**Instance-Specific Guidance:**  
Prioritize checking `c AND d` for "Free shipping" when applicable.
