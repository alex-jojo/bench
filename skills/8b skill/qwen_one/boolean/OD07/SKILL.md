

**Skill:**  
When evaluating promotions, prioritize the following conditions in order:  
1. **If the customer is a first-time buyer (prior_completed_orders = 0)** → Apply **"CNY 20 off"**.  
2. **If the order includes a store-brand item** → Apply **"Double points"**.  
3. **If the order was placed on Saturday or Sunday** → Apply **"Free shipping"**.  
4. **Default**: **"No promotion"**.  

**Instance-Specific Guidance:**  
- The "CNY 20 off" promotion is consistently applied to first-time buyers (a = true) regardless of other factors.  
- "Double points" is triggered by store-brand items (e = true) when other conditions are not met.  
- "Free shipping" is applied for orders placed on weekends (f = true), but exceptions exist (e.g., H18).  
- Unresolved alternative: Some cases (e.g., H18) contradict the expected behavior, suggesting additional conditions or overlapping rules may exist.  

**Unresolved Alternatives:**  
- The role of "membership status" (b) and "order channel" (c) in promotions remains unclear.  
- Conflicts arise when multiple conditions (e.g., e = true and f = true) overlap, requiring further data to refine rules.