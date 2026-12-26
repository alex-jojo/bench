---
name: OD-od12-h20
description: |
  The customer's order meets the following conditions:
---

The customer's order meets the following conditions:  
- **c (placed via app)**: true  
- **e (store-brand item)**: true  
- **f (Saturday)**: true  

The three conditions must collectively use all six facts (a, b, c, d, e, f). Since the first condition (e.g., **c AND e**) is true, the promotion is triggered by this combination. However, the feedback indicates that "No promotion" was incorrect, so the correct promotion must align with the first true condition.  

**Skill**:  
If an order is placed via the app (**c**) and includes a store-brand item (**e**), the promotion is **"Double points"**. If the order is placed on Saturday (**f**), the promotion is **"Free shipping"**.  

**Unresolved Alternative**:  
The conditions could also prioritize **f (Saturday)** over **c AND e**, leading to **"Free shipping"**. The exact mapping depends on the store's prioritization of conditions.  

**Label**: "Double points" (based on **c AND e** being the first true condition).
