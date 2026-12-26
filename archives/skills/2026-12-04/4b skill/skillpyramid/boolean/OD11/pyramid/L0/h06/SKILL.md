---
name: OD-od11-h06
description: |
  The customer's order meets the first condition (a: first order), triggering the \"Double points\" promotion. The submitted label \"CNY 20 off\" was incorrect because the first true condition (a) takes precedence. The facts used in conditions are:
---

The customer's order meets the first condition (a: first order), triggering the "Double points" promotion. The submitted label "CNY 20 off" was incorrect because the first true condition (a) takes precedence. The facts used in conditions are:  
- **Condition 1**: a (first order) → "Double points"  
- **Condition 2**: c (app) and d (subtotal ≥200) → "CNY 20 off" (but c is false, so this condition is invalid)  
- **Condition 3**: b (member), e (store-brand item), f (Saturday) → "Free shipping" (but this is not the first true condition).  

**Unresolved alternative**: The conditions may have been structured differently, but the first true condition (a) clearly applies here. The feedback confirms "CNY 20 off" is wrong, so the correct promotion is "Double points".  

**Skill**: If the customer is a first-order user (a), apply "Double points".  
**Instance-specific guidance**: Check for a (first order) first. If true, use "Double points" regardless of other facts.
