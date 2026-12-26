---
name: OD-od05-h13
description: |
  **Skill Induction for Instance H13**
---

**Skill Induction for Instance H13**  
**Observations:**  
- The input includes all six facts (a: false, b: true, c: true, d: true, e: true, f: true).  
- The correct label was **"CNY 20 off"**, which matches the **merchandise subtotal ≥ CNY 200 (d)**.  

**Provisional Skill:**  
If the **merchandise subtotal before discounts and excluding shipping is ≥ CNY 200 (d)**, apply **"CNY 20 off"**. This is the first condition evaluated in this instance, overriding other true facts (e.g., b, c, e, f).  

**Unresolved Alternatives:**  
- The order of conditions is critical. If **(b AND c)** (member + app) had been the first condition, the label would have been **"Double points"** instead.  
- The role of **(e AND f)** (store-brand + weekend) remains untested in this case.  

**Instance-Specific Guidance:**  
Prioritize **d** (subtotal ≥ CNY 200) as the primary promotion trigger. If **d** is true, **"CNY 20 off"** applies, even if other conditions (e.g., b, c, e, f) are also true.
