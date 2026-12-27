

**Skill:**  
If the order is a first order (a = true), apply **"Double points"**. If the customer is a member (b = true) and placed via the app (c = true), apply **"Double points"**. If the merchandise subtotal is at least CNY 200 (d = true), includes a store-brand item (e = true), and was placed on a weekend (f = true), apply **"CNY 20 off"**. Default is **"No promotion"**.  

**Unresolved Alternative:**  
The conditions could also involve combinations like **(d AND e)** or **(f)** alone, but the first true condition in the sequence takes precedence. For example, if **a** is true, it overrides **d** or **f**.  

**Instance-Specific Guidance:**  
1. **Check a (first order)** first. If true, apply **"Double points"**.  
2. If **a** is false, check **(b AND c)** (member and app). If true, apply **"Double points"**.  
3. If **(b AND c)** is false, check **(d AND e AND f)** (subtotal ≥ 200, store-brand, weekend). If true, apply **"CNY 20 off"**.  
4. If none of the above, default to **"No promotion"**.  

**Key Conflicts:**  
- **a** and **(b AND c)** both lead to **"Double points"**, but **a** is prioritized.  
- **(d AND e AND f)** is a more complex condition but may override other rules if applicable.