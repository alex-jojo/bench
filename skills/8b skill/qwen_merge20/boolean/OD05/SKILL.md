

**Skill:**  
Evaluate the conditions in the following priority order:  
1. **First-time order (a)**: If true, apply **"Double points"**.  
2. **Subtotal ≥ CNY 200 (d)**: If true, apply **"CNY 20 off"** if the condition includes **d AND c (app)**, or **"Free shipping"** if **d** is standalone.  
3. **Weekend purchase (f)**: If true, apply **"Free shipping"**.  

If none of the conditions are true, use the default **"No promotion"**.  

**Instance-Specific Guidance:**  
- **Priority of a**: First-time orders (a) override other conditions unless explicitly overridden by a higher-priority condition (e.g., d).  
- **CNY 20 off**: Requires **d AND c** (app) for confirmation, but standalone **d** may trigger "CNY 20 off" or "Free shipping" depending on condition structure.  
- **Free shipping**: Triggered by **d** (subtotal ≥200) or **f** (weekend), with **d** taking precedence if both are true.  
- **Unresolved Conflicts**:  
  - If **d** is evaluated before **a**, "Free shipping" or "CNY 20 off" may apply instead of "Double points".  
  - The exact mapping of **d** to "CNY 20 off" vs. "Free shipping" depends on whether **c** (app) is included in the condition.  
  - **e** (store-brand item) and **b** (membership) are not explicitly tied to promotions in this structure but may influence other scenarios.  

**Label Selection Logic:**  
- **If a is true** and no higher-priority condition is met: **"Double points"**.  
- **If d is true** and **c** (app) is also true: **"CNY 20 off"**.  
- **If d is true** without **c**: **"Free shipping"**.  
- **If f is true**: **"Free shipping"**.  
- **Else**: **"No promotion"**.  

**Unresolved Alternatives:**  
- The role of **e** (store-brand item) and **b** (membership) remains unclear without explicit condition mappings.  
- If **d** is prioritized over **a**, "Free shipping" may override "Double points" even if **a** is true.  
- The interaction between **c** (app) and **d** (subtotal) for "CNY 20 off" requires further validation.  

**Example Application:**  
- **Order with a = true, d = false, f = false**: **"Double points"**.  
- **Order with a = false, d = true, c = true**: **"CNY 20 off"**.  
- **Order with a = false, d = true, c = false**: **"Free shipping"**.  
- **Order with a = false, d = false, f = true**: **"Free shipping"**.  
- **Order with all conditions false**: **"No promotion"**.