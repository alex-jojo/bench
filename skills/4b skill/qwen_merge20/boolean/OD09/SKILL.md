

**Skill**:  
If the first true condition is **a (first order)**, apply **"Double points"**. If the first true condition is **d (subtotal ≥ CNY 200)**, apply **"CNY 20 off"**. If the first true condition is **f (Saturday/Sunday)**, apply **"Free shipping"**. If the first true condition is **e (store-brand item)**, apply **"CNY 20 off"**. If the first true condition is **b (member) and c (app)**, apply **"Double points"**. If the first true condition is **c (app)**, apply **"Double points"**. If none of the above, use **"No promotion"**.  

**Instance-Specific Guidance**:  
- Prioritize **a** (first order) first. If true, "Double points" applies.  
- If **a** is false, check **d** (subtotal ≥ 200). If true, "CNY 20 off" applies.  
- If **d** is false, check **f** (Saturday/Sunday). If true, "Free shipping" applies.  
- If **f** is false, check **e** (store-brand item). If true, "CNY 20 off" applies.  
- If none of the above, default to "No promotion".  

**Unresolved Alternatives**:  
- The order of conditions **b (member)** and **c (app)** may vary. If **b and c** are true, "Double points" applies.  
- The promotion for **c (app)** alone is "Double points", but this may conflict with other conditions.  
- The exact condition order for **d (subtotal)** and **e (store-brand)** is not fully resolved, but "CNY 20 off" is applied if either is true first.