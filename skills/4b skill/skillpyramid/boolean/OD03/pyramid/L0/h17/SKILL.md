---
name: OD-od03-h17
description: |
  The order is a first order (a = true), which triggers the first condition. According to the conditions, the promotion for a first order is \"Double points\". The submitted label \"Free shipping\" is incorrect.
---

The order is a first order (a = true), which triggers the first condition. According to the conditions, the promotion for a first order is "Double points". The submitted label "Free shipping" is incorrect. 

**Skill:**  
If the customer has zero prior orders (a = true), the promotion is "Double points". This is confirmed by the feedback ruling out "Free shipping".  

**Unresolved Alternative:**  
The order was placed on Saturday (f = true), which could potentially trigger "Free shipping" if the conditions for that promotion were met. However, the first condition (a = true) takes precedence, making "Double points" the correct promotion.  

**Instance-Specific Guidance:**  
Check for the first true condition (a, d, or f) in order. If a = true, "Double points" applies. If a = false, evaluate d (subtotal ≥ CNY 200) or f (Saturday/Sunday).
