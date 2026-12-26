

**Skill:**  
If the customer is a **first-order member** (a AND b true), apply **"Double points"**. If the order is placed via the app (c) and subtotal ≥ CNY 200 (d), apply **"Free shipping"**. If the order includes a store-brand item (e) or is placed on a weekend (f), apply **"CNY 20 off"**. Default is **"No promotion"** if none apply.  

**Instance-Specific Guidance:**  
- **Prioritize** **a AND b** (first-order member) **first**. If true, "Double points" is the promotion.  
- **Check** **c AND d** (app + subtotal ≥200) **only if** **a AND b** is false.  
- **Check** **e OR f** (store-brand or weekend) **only if** **a AND b** and **c AND d** are false.  

**Unresolved Alternative:**  
If the first condition is **a** (first-order) alone, "CNY 20 off" might apply, but the example confirms **a AND b** triggers "Double points".  

**Markdown Skill:**  
If the customer is a **first-order member** (a AND b true), apply **"Double points"**. Otherwise, check **c AND d** (app + subtotal ≥200) for "Free shipping", then **e OR f** (store-brand or weekend) for "CNY 20 off". Default to **"No promotion"** if none apply.