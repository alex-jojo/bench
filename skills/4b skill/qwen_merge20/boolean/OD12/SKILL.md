

**Skill:**  
If the first condition (a = first order) is true, apply **"Double points"**. If the first condition (d = subtotal ≥ CNY 200) is true, apply **"CNY 20 off"**. If the first condition (f = Saturday/Sunday) is true, apply **"CNY 20 off"**. If the first condition (c = app) is true, apply **"Free shipping"**. If the first condition (b = member) is true, apply **"CNY 20 off"**. If none of the above, apply **"No promotion"**.  

**Instance-Specific Guidance:**  
- Prioritize **a (first order)** first. If true, "Double points" applies.  
- If **a** is false, check **d (subtotal ≥ 200)**. If true, "CNY 20 off" applies.  
- If **d** is false, check **f (Saturday/Sunday)**. If true, "CNY 20 off" applies.  
- If **f** is false, check **c (app)**. If true, "Free shipping" applies.  
- If **c** is false, check **b (member)**. If true, "CNY 20 off" applies.  
- If all conditions are false, default to **"No promotion"**.  

**Unresolved Alternatives:**  
- Conflicts arise when **b (member)** is true but **a (first order)** is also true. The priority of **a** over **b** depends on the condition order.  
- The interaction between **c (app)** and **f (Saturday/Sunday)** is ambiguous, but **c** is prioritized over **f** in some cases.  
- The promotion for **b (member)** may vary based on additional facts (e.g., store-brand items or subtotal), but the feedback in examples confirms "CNY 20 off" as the default for **b**.