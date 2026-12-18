---
name: OD-od06-h13
description: |
  **Skill Induction for Instance H13**
---

**Skill Induction for Instance H13**  
**Observations Established:**  
- Facts **a**, **b**, **c**, **d**, and **e** are true; **f** is false.  
- The three conditions and default use **three distinct facts** from the six. Since **a**, **b**, **c**, **d**, and **e** are true, the three conditions must involve these (e.g., **a**, **b**, and **d**).  
- The submitted label **"Free shipping"** is incorrect, ruling it out. The correct label must be among **"Double points"**, **"CNY 20 off"**, or **"No promotion"**.  

**Unresolved Alternatives:**  
- The first true condition could be **a** (no prior orders), **b** (membership), **c** (app), **d** (subtotal ≥200), or **e** (store-brand item).  
- If **d** (subtotal ≥200) is the first true condition, the label would map to **"CNY 20 off"**. If **e** is first, it might trigger **"Free shipping"** (but this is ruled out). If **a** or **b** is first, the label could be **"Double points"**.  

**Instance-Specific Guidance:**  
- Prioritize conditions involving **d** (subtotal ≥200) or **e** (store-brand item) as strong candidates.  
- The default **"No promotion"** applies only if all three conditions are false, which is not the case here.  

**Provisional Skill:**  
If the first true condition among **a**, **b**, **c**, **d**, or **e** is **d** (subtotal ≥200), the label is **"CNY 20 off"**. Otherwise, it depends on the condition order. **"Free shipping"** is invalid here.
