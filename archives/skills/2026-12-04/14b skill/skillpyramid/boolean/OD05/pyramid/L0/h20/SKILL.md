---
name: OD-od05-h20
description: |
  **Skill:**
---

**Skill:**  
If the order was placed via the app **and** the merchandise subtotal is at least CNY 200, apply **"Free shipping"**.  

**Observations:**  
- The order was placed via the app (c = true).  
- Merchandise subtotal is CNY 218 (d = true).  
- These two facts together satisfy the first condition, which maps to "Free shipping" (not "Double points" as submitted).  

**Unresolved Alternatives:**  
- The exact mapping of conditions to labels (e.g., whether "Free shipping" or "CNY 20 off" applies for store-brand items or weekend orders) remains unspecified.  
- Trajectory ID H20 confirms that "Double points" is incorrect when c and d are true.  

**Instance-Specific Guidance:**  
Prioritize conditions combining **order channel** (c) and **subtotal** (d) for "Free shipping" over standalone facts like app usage (c) or weekend orders (f).
