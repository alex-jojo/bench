---
name: OD-od02-h02
description: |
  The example shows that when the order is placed on Saturday (fact **f** is true), the promotion is **\"Free shipping\"**. This suggests that the first condition in the evaluation checks for **f** (order day is Saturday), leading to \"Free shipping\". However, the three conditions must collectively use all six facts (**a, b, c, d, e, f**) exactly once.
---

The example shows that when the order is placed on Saturday (fact **f** is true), the promotion is **"Free shipping"**. This suggests that the first condition in the evaluation checks for **f** (order day is Saturday), leading to "Free shipping". However, the three conditions must collectively use all six facts (**a, b, c, d, e, f**) exactly once. 

**Key Observations:**
- **f** (Saturday) is true, and it directly triggers "Free shipping" in this case.
- The other facts (**a, b, c, d, e**) are not used in this example, but they must be part of the other conditions. For instance, **b** (membership) and **c** (app) might be part of a later condition (e.g., "Double points" if both are true), while **d** (subtotal ≥ 200) and **e** (store-brand item) could be part of another condition (e.g., "CNY 20 off" if both are true).

**Unresolved Alternatives:**
- The conditions might be structured differently (e.g., **b** or **c** as the first condition), but the example confirms **f** is the first true condition here. 
- The default "No promotion" applies only if all three conditions are false, but this case does not reach that.

**Skill for Future Cases:**  
If the order is placed on **Saturday (f)**, apply **"Free shipping"**. This is the first true condition in this example, but other conditions involving **a, b, c, d, e** must be evaluated in sequence for other cases.  

**Instance-Specific Guidance:**  
Check **f** first. If true, "Free shipping" applies. Otherwise, evaluate remaining facts in order.
