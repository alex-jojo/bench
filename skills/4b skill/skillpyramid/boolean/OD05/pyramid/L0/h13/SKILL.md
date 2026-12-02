---
name: OD-od05-h13
description: |
  The correct promotion for the order is **\"CNY 20 off\"**. The conditions evaluated in order are:
---

The correct promotion for the order is **"CNY 20 off"**. The conditions evaluated in order are:  
1. **(a and f)** → False (customer is not a first-order customer, and the order is on Saturday, but "a" is false).  
2. **(d and e)** → True (subtotal ≥ 200 and includes a store-brand item).  

Since the second condition is met, "CNY 20 off" is applied.  

**Skill**: If the order has a subtotal ≥ CNY 200 **and** includes a store-brand item, the promotion is "CNY 20 off" (checked before other conditions).  
**Unresolved Alternative**: If the order is on Saturday/Sunday (f), "Free shipping" might also apply, but the first true condition (d and e) takes precedence.  
**Instance-specific Guidance**: Prior orders and membership status do not trigger promotions in this case, as they are covered by later conditions.
