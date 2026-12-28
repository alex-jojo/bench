---
name: OD-od01-h16
description: |
  **Skill:**
---

**Skill:**  
The store applies promotions in this order:  
1. **If the order was placed on Saturday or Sunday (f)** → **"CNY 20 off"**.  
2. **If the customer is a first-time order (a) and used the app (c)** → [reuse skill: double-points-first-order-app | when: a and c | provides: "Double points"]  
3. **If the merchandise subtotal is ≥ CNY 200 (d)** → **"Free shipping"**.  
Default: **"No promotion"**.  

**Observations:**  
- In the example, **f (Saturday)** is true, so "CNY 20 off" applies, overriding other conditions.  
- **a (first order)** is true but not checked first, as **f** is prioritized.  
- **d (subtotal < 200)** is false, so no "Free shipping".  

**Untested Possibility:**  
If the order day is not Saturday/Sunday, but the customer is a first-time order (a) and used the app (c), the promotion would be "Double points" via the reused skill. This remains untested in the current example.  

**Instance-Specific Guidance:**  
- Always check **f (Saturday/Sunday)** first.  
- If **f** is false, check **a (first order)** and **c (app usage)** together.  
- If **a and c** are true, apply "Double points" via the reused skill.  
- If **a and c** are false, check **d (subtotal ≥ 200)**.  
- If all are false, default to "No promotion".  

**Unresolved Alternative:**  
The promotion for **a and c** could be "Double points" or "No promotion" if **f** is false. The example does not test this scenario.
