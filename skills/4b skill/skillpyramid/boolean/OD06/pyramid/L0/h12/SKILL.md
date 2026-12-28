---
name: OD-od06-h12
description: |
  **Skill:**
---

**Skill:**  
If the order includes a store-brand item (e) and the merchandise subtotal is at least CNY 200 (d), the promotion is **"Free shipping"**.  

**Tested Possibility:**  
In the given example, the order met conditions **d** (subtotal ≥ 200) and **e** (store-brand item), triggering "Free shipping".  

**Unresolved Alternative:**  
Other combinations of facts (e.g., **a** and **f**, or **b** and **c**) may apply in different scenarios, but the example does not test them.  

**Instance-Specific Guidance:**  
- Check if **d** and **e** are true first. If so, apply "Free shipping".  
- If not, evaluate other conditions (e.g., **a** and **f**, or **b** and **c**) in order.  
- If none apply, default to "No promotion".  

**Note:** This conclusion is based on the single example provided and may not cover all edge cases.
