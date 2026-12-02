---
name: OD-od07-h04
description: |
  The promotion applied in this instance was **\"CNY 20 off\"**, determined by the second condition: **\"The order includes a store-brand item (e) and was placed on Saturday (f)\"**. This condition is the first true among the three evaluated in sequence.
---

The promotion applied in this instance was **"CNY 20 off"**, determined by the second condition: **"The order includes a store-brand item (e) and was placed on Saturday (f)"**. This condition is the first true among the three evaluated in sequence. 

**Skill Induction:**  
The conditions are evaluated in order, with the first true condition determining the promotion. The three conditions are:  
1. **(a AND b)** → "Double points" (first order and member).  
2. **(e AND f)** → "CNY 20 off" (store-brand item + Saturday).  
3. **(c OR d)** → "Free shipping" (app or subtotal ≥200).  

**Tested Possibility:**  
In this case, **a (first order)** is true, but **b (member)** is false, making the first condition false. **e (store-brand)** and **f (Saturday)** are both true, triggering the second condition.  

**Untested Alternative:**  
If the first condition (a AND b) were true, the promotion would be "Double points". If the second condition were false, the third condition (c OR d) would apply. However, this example confirms the second condition is valid when e and f are true.  

**Instance-Specific Guidance:**  
- **"CNY 20 off"** applies when **e (store-brand)** and **f (Saturday)** are both true.  
- **"No promotion"** is the default if none of the conditions are met.  

**Unresolved Alternative:**  
The structure of the conditions (e.g., whether "e AND f" or "e OR f") could vary, but the example confirms the second condition is valid in this case.
