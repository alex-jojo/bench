

**Skill:**  
Evaluate the three conditions in order. If any condition is true, apply the corresponding promotion. If none are true, apply "No promotion".  

**Conditions:**  
1. **(a AND d)** → "Double points" (first order and subtotal ≥ CNY 200)  
2. **(b AND c)** → "Double points" (member and app order)  
3. **(e AND f)** → "Free shipping" (store-brand item and weekend order)  

**Default:** "No promotion" (applies if none of the conditions are true).  

**Instance-Specific Guidance:**  
- Check **a** and **d** first. If both are true, apply "Double points".  
- If false, check **b** and **c**. If both are true, apply "Double points".  
- If false, check **e** and **f**. If both are true, apply "Free shipping".  
- If all conditions fail, apply "No promotion".  

**Unresolved Alternatives:**  
- The conditions could be structured differently (e.g., **d AND e**, **f**, or **a** alone).  
- The exact mapping of facts to conditions depends on the instance, but the priority is to evaluate them in order.  

**Note:** This skill synthesizes the most consistent patterns from the sources, prioritizing first-order and membership status for "Double points", and app/subtotal or weekend for "Free shipping". The default applies when no conditions are met.