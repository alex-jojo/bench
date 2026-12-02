---
name: OD-od07-h01
description: |
  The correct promotion applied was **\"CNY 20 off\"**, triggered by the customer being a **Member (b)** and placing the order via the **App (c)**. This aligns with the condition that combines **b and c** to yield \"CNY 20 off\".
---

The correct promotion applied was **"CNY 20 off"**, triggered by the customer being a **Member (b)** and placing the order via the **App (c)**. This aligns with the condition that combines **b and c** to yield "CNY 20 off". 

**Skill Induction:**  
The conditions are evaluated in sequence, with each condition using two facts (e.g., b and c for "CNY 20 off"). The first true condition determines the promotion. In this case, **b (member) and c (app)** being true triggered the "CNY 20 off" promotion. The remaining facts (a, d, e, f) are used in other conditions but were not met in this instance.  

**Instance-Specific Guidance:**  
- If a customer is a **Member** and uses the **App**, the promotion is **"CNY 20 off"**.  
- If the order is a **first order (a)** and subtotal ≥ CNY 200 (d), the promotion is **"Double points"**.  
- If the order includes a **store-brand item (e)** and is placed on **Saturday/Sunday (f)**, the promotion is **"Free shipping"**.  
- Otherwise, the default is **"No promotion"**.  

**Unresolved Alternative:**  
The condition for "CNY 20 off" could also involve **a (first order)** and **b (member)**, but the correct application here relied on **b and c**. This suggests that the promotion may vary based on combinations of facts not fully specified in the task.
