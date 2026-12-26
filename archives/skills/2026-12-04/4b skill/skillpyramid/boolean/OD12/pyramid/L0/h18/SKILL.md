---
name: OD-od12-h18
description: |
  **Skill:**
---

**Skill:**  
If the order is placed via the app (**c**) and the merchandise subtotal is at least CNY 200 (**d**), the promotion is **"CNY 20 off"**.  

**Explanation:**  
The order meets **c** (app) and **d** (subtotal ≥200), triggering the first true condition. The promotion "CNY 20 off" is applied. Other conditions (e.g., first order **a**, weekend **f**, or store-brand **e**) are not required here.  

**Unresolved Alternatives:**  
- If the app and subtotal conditions are not met, the promotion could depend on **a** (first order) or **f** (weekend), but these are not tested in this case.  
- The use of **e** (store-brand) and **b** (membership) in other conditions remains unverified.  

**Instance-Specific Guidance:**  
Check **c** and **d** first. If both are true, apply "CNY 20 off". Otherwise, evaluate remaining conditions.
