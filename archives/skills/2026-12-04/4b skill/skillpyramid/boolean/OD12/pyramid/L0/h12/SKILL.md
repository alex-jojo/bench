---
name: OD-od12-h12
description: |
  **Skill:**
---

**Skill:**  
In this instance, the three conditions are evaluated in order:  
1. **(a and b)** → "Double points" (first order and member).  
2. **(c and d)** → "CNY 20 off" (app order and subtotal ≥ CNY 200).  
3. **(e and f)** → "Free shipping" (store-brand item and weekend).  

If none of these conditions are met, the default **"No promotion"** is applied.  

**Observations:**  
- The customer’s order meets **e (store-brand item)** but not **f (weekend)**, so the third condition is false.  
- The first condition fails because **b (member)** is false.  
- The second condition fails because **c (app)** is false and **d (subtotal)** is below 200.  

**Untested Possibility:**  
The conditions could involve **OR** logic (e.g., **e or f**), but the example shows that **e** alone is insufficient to trigger a promotion.  

**Instance-Specific Guidance:**  
Check all six facts against the three conditions in order. If none apply, default to "No promotion."
