

**Skill:**  
If the customer is a **first-order user (a)**, apply **"Double points"**.  
If **a** is false, check if the customer is a **member (b)** and placed the order via the **app (c)**. If true, apply **"CNY 20 off"**.  
If **a** and **b and c** are false, check if the order has a **subtotal ≥ CNY 200 (d)**, includes a **store-brand item (e)**, and was placed on **Saturday/Sunday (f)**. If true, apply **"Free shipping"**.  
If none of the conditions are met, apply **"No promotion"**.  

**Instance-Specific Guidance:**  
- Prioritize **a (first order)** first. If true, "Double points" is the default.  
- If **a** is false, evaluate **b and c** (member + app) for "CNY 20 off".  
- If **b and c** is false, check **d, e, f** (subtotal, store-brand, weekend) for "Free shipping".  
- Unresolved: Conditions like **d and not e** or **f and not d** may apply in other scenarios, but the current hierarchy prioritizes **a** > **b and c** > **d, e, f**.  

**Unresolved Alternative:**  
The conditions could involve combinations like **d and not e** or **f and not d**, but the provided examples confirm the priority of **a** > **b and c** > **d, e, f**. Further data is needed to resolve conflicts between these structures.