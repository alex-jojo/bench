

**Skill for Promotion Selection:**

**Guidance:**  
Promotions are determined by evaluating conditions in the following order:  
1. **Double points** applies if the order is via the app (`c`), or the customer is a member (`b`), or it's the customer's first order (`a`).  
2. **CNY 20 off** applies if the subtotal is ≥ CNY 200 (`d`), includes a store-brand item (`e`), or placed on Saturday/Sunday (`f`).  
3. **Free shipping** applies only if the order is placed on Saturday/Sunday (`f`) and none of the above conditions for Double points or CNY 20 off are met.  
4. **No promotion** is the default if none of the above conditions are satisfied.  

**Unresolved Alternatives:**  
- Conflicts arise when multiple conditions overlap (e.g., an order placed on Saturday with a subtotal ≥200). The priority order (Double points > CNY 20 off > Free shipping) resolves such cases.  
- The exact mapping of conditions to labels depends on the instance's specific conditions, requiring careful alignment of facts.  

**Example Trajectory:**  
- **H03** (member, subtotal ≥200, store-brand): `d` (subtotal) triggers "CNY 20 off".  
- **H05** (Saturday): `f` triggers "Free shipping".  
- **H06** (app): `c` triggers "Double points".  

**Key Insight:** Prioritize app usage and membership for Double points, and subtotal/store-brand for CNY 20 off. Saturday/Sunday triggers Free shipping only if other conditions fail.