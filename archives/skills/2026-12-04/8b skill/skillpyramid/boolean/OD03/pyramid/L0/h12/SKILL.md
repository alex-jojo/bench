---
name: OD-od03-h12
description: |
  **Skill Induction for Instance H12**
---

**Skill Induction for Instance H12**  
Observations:  
- The customer is a **member** (fact **b**), placed the order via the **app** (fact **c**), and is a **first-time order** (fact **a**). All three conditions are true.  
- The **merchandise subtotal** (CNY 86) is below the CNY 200 threshold (fact **d** is false), and no store-brand items (fact **e** is false) or weekend order (fact **f** is false) are present.  

**Provisional Skill**:  
When **fact b** (membership status is "Member") is true and evaluated **before** other conditions, the promotion is **"CNY 20 off"**.  

**Unresolved Alternatives**:  
- If **fact a** (first order) or **fact c** (app placement) were prioritized earlier, the promotion might differ. However, the correct feedback confirms **"CNY 20 off"** for this instance, ruling out other labels.  
- The example does not confirm whether **fact d** (subtotal ≥ CNY 200) or **fact e** (store-brand items) could trigger promotions, as they are false here.  

**Instance-Specific Guidance**:  
Prioritize **fact b** (membership status) as the primary trigger for **"CNY 20 off"** when multiple conditions are true. Always verify the evaluation order of conditions to avoid misattribution.
