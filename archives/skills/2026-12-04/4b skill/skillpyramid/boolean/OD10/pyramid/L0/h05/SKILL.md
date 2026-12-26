---
name: OD-od10-h05
description: |
  The order meets condition **f** (placed on Saturday), which triggers the promotion **\"Free shipping\"**. The submitted label **\"Double points\"** was incorrect because the first true condition is **f**, not **a** (first order).
---

The order meets condition **f** (placed on Saturday), which triggers the promotion **"Free shipping"**. The submitted label **"Double points"** was incorrect because the first true condition is **f**, not **a** (first order). 

**Skill:**  
If the order is placed on a weekend (**f**), apply **"Free shipping"**. If the order is a first order (**a**) and meets other conditions, check **b** (membership) and **c** (app) for "Double points". If none apply, default to **"No promotion"**.  

**Unresolved Alternative:**  
The mapping of conditions to promotions may vary, but in this case, **f** (Saturday) is the first true condition, so "Free shipping" is correct.
