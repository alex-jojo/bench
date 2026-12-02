

**Skill:**  
If the customer is a first order (a) and placed via the app (c), apply **"Double points"**. If the customer is a member (b) and the order is on a weekend (f), apply **"Free shipping"**. If the subtotal is ≥ CNY 200 (d), apply **"CNY 20 off"**. Otherwise, use **"No promotion"** as the default.  

**Instance-Specific Guidance:**  
1. **Check a and c first** (first order + app). If true, apply "Double points".  
2. **If a or c is false**, check b and f (member + weekend). If true, apply "Free shipping".  
3. **If b or f is false**, check d (subtotal ≥200). If true, apply "CNY 20 off".  
4. **If none apply**, default to "No promotion".  

**Unresolved Alternatives:**  
- If the order includes a store-brand item (e) or is placed on a weekday (not f), the promotion depends on the first true condition in the hierarchy.  
- Conflicts arise if multiple conditions (e.g., e and d) are true but not prioritized in the order.  

**Label:** "Double points", "Free shipping", "CNY 20 off", or "No promotion" based on the first true condition.