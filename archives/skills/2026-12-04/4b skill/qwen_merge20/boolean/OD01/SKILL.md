

**Skill:**  
If the order is a first order (a) and the customer is a member (b), the promotion is **"Double points"**. If the order is placed via the app (c) and the subtotal is at least CNY 200 (d), the promotion is **"CNY 20 off"**. If the order is on Saturday/Sunday (f) and includes a store-brand item (e), the promotion is **"Free shipping"**. Otherwise, the default is **"No promotion"**.  

**Instance-Specific Guidance:**  
- **Prioritize a (first order)** first. If true, apply **"Double points"**.  
- If a is false, check **c and d** (app + subtotal ≥ 200) for **"CNY 20 off"**.  
- If neither applies, check **f and e** (Saturday + store-brand item) for **"Free shipping"**.  
- If all conditions are false, use **"No promotion"**.  

**Unresolved Alternative:**  
- If the first true condition is **b and c** (member + app), "Double points" applies.  
- If the first true condition is **f** (Saturday), "Free shipping" applies.  
- The priority of conditions depends on the order of evaluation, which is not explicitly defined in the task.  

**Label:** "Double points"