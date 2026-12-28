---
name: OD-od02-h20
description: |
  The example demonstrates that when the customer is a **member (b)**, the promotion is **\"Double points\"**, even if they are not a first-order customer (a is false). This aligns with the first condition being **(a or b)**, which triggers \"Double points\".
---

The example demonstrates that when the customer is a **member (b)**, the promotion is **"Double points"**, even if they are not a first-order customer (a is false). This aligns with the first condition being **(a or b)**, which triggers "Double points". 

**Skill:**  
If the customer is a **member (b)** or a **first-order customer (a)**, the promotion is **"Double points"**. Otherwise, check the next conditions:  
- If the **subtotal ≥ CNY 200 (d)** or the order includes a **store-brand item (e)**, the promotion is **"CNY 20 off"**.  
- If the order was placed on **Saturday/Sunday (f)**, the promotion is **"Free shipping"**.  
- If none apply, the default is **"No promotion"**.  

**Unresolved Alternative:**  
The conditions could also involve combinations like **(b and c)** (member + app) for "Double points", but the example confirms **(a or b)** is the first valid condition. The structure of conditions must ensure all six facts are used exactly once.  

**Instance-Specific Guidance:**  
In this case, **b (member)** is true, so "Double points" is applied, regardless of other facts.
