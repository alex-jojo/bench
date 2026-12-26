

**Skill:**  
Evaluate the conditions in the following priority order: **a (first order) > b (member) > c (app) > d (subtotal ≥200) > e (store-brand) > f (Saturday)**. The first true condition determines the promotion:  
- **a or b** → "Double points"  
- **c or d** → "CNY 20 off"  
- **e or f** → "Free shipping"  
- **All false** → "No promotion"  

**Guidance:**  
- **Priority Order:** First check for a (first order) or b (member) for "Double points". If false, check c (app) or d (subtotal ≥200) for "CNY 20 off". If false, check e (store-brand) or f (Saturday) for "Free shipping".  
- **Conflicts:** If multiple conditions (e.g., e and f) are true, the first in the priority order determines the promotion. For example, e (store-brand) overrides f (Saturday) if e is evaluated first.  
- **Unresolved Alternatives:** The exact mapping of conditions to promotions (e.g., e → "Free shipping" vs. "CNY 20 off") depends on the evaluation order, which is not explicitly defined. Use the priority order to resolve ambiguity.  

**Example:**  
- If **e (store-brand)** is true and evaluated before f (Saturday), promotion is "Free shipping".  
- If **d (subtotal ≥200)** is true and evaluated before e, promotion is "CNY 20 off".  
- If **a (first order)** is true, promotion is "Double points" regardless of other conditions.  

**Default:** If all three conditions are false, apply "No promotion".