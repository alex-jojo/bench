---
name: OD-od05-h05
description: |
  **Provisional Skill for Instance H05**
---

**Provisional Skill for Instance H05**  
If the order was placed on **Saturday or Sunday (f)** *and* the **merchandise subtotal is ≥ CNY 200 (d)**, apply **"Free shipping"**.  

**Observations from H05**:  
- **f (Saturday)** and **d (218 CNY)** are both true → triggers "Free shipping".  
- Other facts (e.g., membership, first order, non-app channel) are irrelevant here.  

**Unresolved Alternatives**:  
- No evidence rules out other conditions (e.g., "CNY 20 off" via b AND d) but "Free shipping" was applied first.  
- The order of conditions is critical; this skill assumes **(f AND d)** is evaluated before other combinations.  

**Future Guidance**:  
Prioritize checking **weekend + subtotal ≥ 200** for "Free shipping" in similar cases.
