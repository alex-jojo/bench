

### Skill Induction for Promotion Application

**Rule:**  
If the order includes a store-brand item **and** was placed on a weekend (Saturday or Sunday), apply **CNY 20 off**.  
Otherwise, if the order is the customer's first order **and** was placed through the app, apply **CNY 20 off**.  
Otherwise, if the order includes a store-brand item **and** the merchandise subtotal is ≥ CNY 200, apply **Free shipping**.  
Otherwise, apply **No promotion**.

**Supporting Trajectories:**  
- **H04**, **H06**, **H18**: Orders with store-brand items and weekend placements trigger **CNY 20 off** or **Free shipping**.  
- **H01**, **H09**: First-order (a) + app (c) triggers **CNY 20 off**.  
- **H15**, **H18**: Store-brand item + subtotal ≥ CNY 200 triggers **Free shipping**.  

**Unresolved Alternatives:**  
- Cases where **a** (first order) and **c** (app) are true but **e** (store-brand) is false (e.g., H01, H09) may not align with the rule if other conditions are unaccounted for.  
- The interaction between **d** (subtotal ≥ CNY 200) and **e** (store-brand) for **Free shipping** needs further validation against edge cases.  

**Instance-Specific Guidance:**  
Prioritize the **store-brand + weekend** rule first, followed by **first-order + app**, then **store-brand + subtotal ≥ CNY 200**. Default to **No promotion** if none apply.