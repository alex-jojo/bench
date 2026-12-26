---
name: OD-od05-h06
description: |
  **Skill:**
---

**Skill:**  
If the customer's first order (a) and membership status is "Member" (b) are both true, apply "Double points".  

**Observations:**  
- The order meets **a (first order)** and **b (Member)**, triggering "Double points".  
- Other facts (c: app, d: subtotal < 200, e: no store-brand, f: not weekend) do not satisfy any other conditions.  

**Unresolved Alternatives:**  
- The condition "c and d" (app + subtotal ≥ 200) is false here.  
- The condition "e or f" (store-brand or weekend) is false.  
- The default "No promotion" is not triggered.  

**Instance-Specific Guidance:**  
- Always check **a and b** first for "Double points".  
- If the subtotal is ≥ 200 and order is via app, "CNY 20 off" might apply.  
- Weekend orders (f) or store-brand items (e) could trigger other promotions, but these are not met here.
