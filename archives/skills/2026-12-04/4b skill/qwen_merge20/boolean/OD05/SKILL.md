

**Markdown Skill:**  
If the customer is a first order (a = true), apply **"Double points"**. Otherwise, check if the merchandise subtotal is at least CNY 200 (d = true), apply **"CNY 20 off"**. If not, check if the order was placed on Saturday or Sunday (f = true), apply **"Free shipping"**. Default to **"No promotion"** if none apply.  

**Instance-Specific Guidance:**  
- **a (first order)** takes priority over other conditions.  
- **d (subtotal ≥ CNY 200)** is evaluated next if a is false.  
- **f (weekend)** is the last condition checked before defaulting to "No promotion".  
- Unresolved alternatives: If conditions involve combinations like (b AND c) or (e OR f), they are not tested here.  

**Unresolved Alternative:**  
The order could also meet **a AND b** (first order + member) for "Double points", but the default "No promotion" applies only when none of the three conditions are met.