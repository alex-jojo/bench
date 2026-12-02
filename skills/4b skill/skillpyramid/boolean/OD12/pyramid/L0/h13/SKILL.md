---
name: OD-od12-h13
description: |
  The three conditions are combinations of two facts each, evaluated in order. If none are true, the default applies. The example shows that when **a (first order)** is true but **c (app)** is false, **b (member)** is true but **d (subtotal ≥200)** is false, and **f (Saturday/Sunday)** is true but **e (store-brand)** is false, all three conditions fail, triggering the default.
---

The three conditions are combinations of two facts each, evaluated in order. If none are true, the default applies. The example shows that when **a (first order)** is true but **c (app)** is false, **b (member)** is true but **d (subtotal ≥200)** is false, and **f (Saturday/Sunday)** is true but **e (store-brand)** is false, all three conditions fail, triggering the default. 

**Skill:**  
If none of the three conditions (a ∧ c, b ∧ d, e ∧ f) are true, the promotion is **"CNY 20 off"**.  

**Instance-specific guidance:**  
- Check if **a** and **c** are both true (first order via app).  
- Else, check if **b** and **d** are both true (member with subtotal ≥200).  
- Else, check if **e** and **f** are both true (store-brand on weekend).  
- If none apply, default to **"CNY 20 off"**.  

**Unresolved alternatives:**  
The conditions could also involve ORs (e.g., a ∨ c, b ∨ d, e ∨ f), but the example confirms ANDs are used. Future cases must test whether the conditions are structured with ANDs or ORs.
