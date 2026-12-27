

```markdown
If the order is a **first order (a)** and placed through the **app (c)** → **"Double points"**.  
If the order includes a **store-brand item (e)** and was placed on **Saturday (f)** → **"CNY 20 off"**.  
If the customer is a **member (b)** and the subtotal is at least CNY 200 (d) → **"Free shipping"**.  
Otherwise → **"No promotion"**.  

**Instance-Specific Guidance:**  
- Prioritize **a and c** first. If true, apply "Double points".  
- If not, check **e and f** for "CNY 20 off".  
- If not, check **b and d** for "Free shipping".  
- Default to "No promotion" if none apply.  

**Unresolved Alternative:**  
- If the first condition (a and c) is false but **e and f** are true, "CNY 20 off" applies.  
- If **b and d** are true but **e and f** are false, "Free shipping" overrides "CNY 20 off".  
```