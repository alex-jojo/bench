

**Skill:**  
Evaluate promotions in this order:  
1. **Check if the subtotal ≥ CNY 200 (d)** → Apply **"CNY 20 off"**.  
2. **Else, check if app (c) AND weekend (f)** → Apply **"Free shipping"**.  
3. **Else, check if membership (b) AND weekend (f)** → Apply **"Double points"**.  
4. **Else, check if first order (a)** → Apply **"Double points"**.  
5. **Else, check if store-brand item (e)** → Apply **"Free shipping"**.  
6. **Default to "No promotion"** if none of the above.  

**Instance-Specific Guidance:**  
- **Priority of d (subtotal ≥200)** ensures "CNY 20 off" is triggered first, overriding other conditions.  
- **App (c) + weekend (f)** and **membership (b) + weekend (f)** are prioritized to align with observed outcomes (e.g., H02, H06).  
- **First order (a)** and **store-brand item (e)** are secondary but still valid for "Double points" or "Free shipping" if earlier conditions fail.  
- **Unresolved Conflicts:**  
  - If **c AND d** (app + subtotal ≥200) are both true, "Double points" applies (H09), overriding "CNY 20 off" due to condition order.  
  - **Weekend (f)** can trigger multiple promotions (e.g., "Free shipping" via c + f, "Double points" via b + f), but the first true condition determines the outcome.  

**Label Mapping:**  
- **"CNY 20 off"** → d (subtotal ≥200).  
- **"Free shipping"** → c + f (app + weekend) or e (store-brand item).  
- **"Double points"** → b + f (membership + weekend) or a (first order).  
- **"No promotion"** → All conditions false.  

**Example Application:**  
- Order with **d = true** → "CNY 20 off" (H01).  
- Order with **c = true, f = true** → "Free shipping" (H02).  
- Order with **b = true, f = true** → "Double points" (H06).  
- Order with **a = true** → "Double points" (H016).  
- Order with **e = true** → "Free shipping" (H011).  
- Order with none of the above → "No promotion" (H04).