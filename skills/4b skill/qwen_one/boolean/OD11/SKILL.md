

### Skill: Promotion Logic Based on Order Conditions

**Rule:**  
The store applies promotions based on the following conditions in order:  
1. **Double points** if the customer is a **first-time order** (a = true), **subtotal ≥ CNY 200** (d = true), and **includes a store-brand item** (e = true).  
2. **Free shipping** if the order is placed on **Saturday/Sunday** (f = true) and the customer is a **Member** (b = true).  
3. **CNY 20 off** if the **subtotal ≥ CNY 200** (d = true) and **includes a store-brand item** (e = true).  
4. **No promotion** if none of the above conditions are met.  

**Key Observations:**  
- **"CNY 20 off"** applies when **d = true** and **e = true**, regardless of other factors (e.g., H05, H17).  
- **"Free shipping"** is only applicable when **f = true** and **b = true** (e.g., H12).  
- **"Double points"** is only applicable for **first-time orders** (a = true) with **d = true** and **e = true** (e.g., H04).  
- **"No promotion"** is the default when none of the conditions are met (e.g., H03, H18).  

**Unresolved Alternatives:**  
- Conflicts arise when **d = true** and **e = true** but the correct label is **"No promotion"** (e.g., H06, H18). This suggests that **f = true** or **b = true** might override the "CNY 20 off" condition in some cases, but the rules are not explicitly defined.  

**Instance-Specific Guidance:**  
- Prioritize **"CNY 20 off"** when **d = true** and **e = true** (regardless of other factors).  
- Use **"Free shipping"** only when **f = true** and **b = true**.  
- Use **"Double points"** only for **first-time orders** with **d = true** and **e = true**.  
- Default to **"No promotion"** if none of the above apply.  

This logic aligns with the majority of cases where promotions are correctly applied, though exceptions exist due to overlapping conditions.