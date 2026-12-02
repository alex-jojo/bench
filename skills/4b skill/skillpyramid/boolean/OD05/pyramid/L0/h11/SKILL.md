---
name: OD-od05-h11
description: |
  **Skill:**
---

**Skill:**  
If the customer is a first order (a) **or** the order was placed on Saturday/Sunday (f), the promotion is **"Double points"**. If the customer is a member (b) **or** the subtotal is at least CNY 200 (d), the promotion is **"CNY 20 off"**. If the order was placed via the app (c) **or** the order includes a store-brand item (e), the promotion is **"Free shipping"**. If none of these conditions are met, the default is **"No promotion"**.  

**Observations:**  
- In the example, the order was placed on **Saturday (f)**, triggering the first condition (a OR f), resulting in **"Double points"**.  
- The other conditions (b, d, c, e) were false, so the first true condition applied.  

**Unresolved Alternative:**  
The structure of conditions could vary if the first condition instead used **a AND f** or other combinations, but the example confirms the current logic.  

**Instance-Specific Guidance:**  
Check **a OR f** first. If true, apply "Double points". Otherwise, check **b OR d**, then **c OR e**. If none apply, use "No promotion".
