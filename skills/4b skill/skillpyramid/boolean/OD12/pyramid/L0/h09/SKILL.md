---
name: OD-od12-h09
description: |
  The customer is a \"Member\" (b is true) and the order was placed on Saturday (f is true). Conditions are evaluated in order, so the first true condition is **b (member)**. The promotion for being a member is **\"Double points\"**. The submitted label \"No promotion\" was incorrect because the member status triggered the promotion.
---

The customer is a "Member" (b is true) and the order was placed on Saturday (f is true). Conditions are evaluated in order, so the first true condition is **b (member)**. The promotion for being a member is **"Double points"**. The submitted label "No promotion" was incorrect because the member status triggered the promotion. 

**Skill:**  
If the customer is a "Member" (b), apply **"Double points"**. If no conditions are met, use "No promotion".  

**Unresolved Alternative:**  
Could "Free shipping" apply if the order was placed on Saturday (f)? However, the first true condition (b) takes precedence, so "Double points" is the correct promotion.  

**Instance-specific Guidance:**  
Check member status first. If true, use "Double points". Otherwise, evaluate other conditions.
