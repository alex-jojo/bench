---
name: OD-od11-h19
description: |
  The instance's conditions are evaluated as follows:
---

The instance's conditions are evaluated as follows:  
- **a (first order)**, **b (member)**, and **c (app)** are all true → **Condition 1** applies.  
- **d (subtotal < 200)** is false, **e (store-brand item)** is false, and **f (weekend)** is false → **Conditions 2 and 3** are false.  
- **Default** ("No promotion") is not triggered because Condition 1 is true.  

**Skill**:  
If a customer has a first order, is a member, and placed via the app, the promotion is **"Double points"**.  

**Feedback**:  
The submitted label "Free shipping" is incorrect. The correct promotion for this case is **"Double points"**.  

**Unresolved alternatives**:  
- The default "No promotion" could apply if all conditions are false, but in this case, Condition 1 is true.  
- The promotion "CNY 20 off" (Condition 2) requires a subtotal ≥ CNY 200, which is not met here.  
- The promotion "Free shipping" (Condition 3) requires a store-brand item, which is absent.  

**Instance-specific guidance**:  
Check for first-order, membership, and app-based conditions first. If met, apply "Double points".
