---
name: OD-od09-h18
description: |
  **Skill:**
---

**Skill:**  
If the customer is a **Member**, placed the order via the **App**, and the order was on a **Saturday/Sunday**, apply **"CNY 20 off"**.  

**Observations:**  
- Trajectory **H18** confirms that **b (Member)**, **c (App)**, and **f (Saturday)** being true triggers **"CNY 20 off"**.  
- The **merchandise subtotal (d)** and **first-order status (a)** were also true but did not override this condition.  
- **e (store-brand item)** was false, so it did not affect the outcome.  

**Unresolved Alternatives:**  
- It is unclear whether **"CNY 20 off"** depends on **d (subtotal ≥ CNY 200)** or if other combinations (e.g., **a + d**) could also trigger it.  
- The role of **a (first order)** and **d (subtotal)** in other conditions remains untested.  

**Instance-Specific Guidance:**  
Prioritize checking for **b + c + f** first, as this combination was confirmed to apply **"CNY 20 off"** in this case.
