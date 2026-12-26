

**Skill:**  
Evaluate promotions in the following order:  
1. **If the customer's first order (a)** is true → **"Double points"**.  
2. **Else, if the subtotal ≥ CNY 200 (d)** is true → **"CNY 20 off"**.  
3. **Else, if the order is on Saturday (f)** is true → **"Free shipping"**.  
4. **Else, default to "No promotion"**.  

**Instance-Specific Guidance:**  
- **Prioritize a (first order)** as the highest priority condition for "Double points."  
- **Check d (subtotal ≥200)** next for "CNY 20 off."  
- **Check f (Saturday)** for "Free shipping" if previous conditions fail.  
- **"No promotion"** applies only if all conditions (a, d, f) are false, despite other facts like e (store-brand) or b (membership) being true.  

**Unresolved Alternatives:**  
- **e (store-brand item)** may trigger "Double points" if a is false, but this depends on condition ordering not explicitly tested here.  
- **Membership (b)** or **app order (c)** may interact with other conditions in untested scenarios.  
- **Combination of d and e** could override default logic, but this requires explicit condition mapping.  

**Label Mapping:**  
- **a → Double points**  
- **d → CNY 20 off**  
- **f → Free shipping**  
- **Default → No promotion**  

**Example Application:**  
- If **a = True**, apply "Double points" regardless of other facts.  
- If **a = False** but **d = True**, apply "CNY 20 off".  
- If **a = False**, **d = False**, but **f = True**, apply "Free shipping".  
- If **a = False**, **d = False**, **f = False**, default to "No promotion".  

This structure aligns with majority of sources (H01, H02, H03, H09, H20) and resolves conflicts by prioritizing a first. Unresolved cases (e.g., e triggering "Double points" without a) require further data.