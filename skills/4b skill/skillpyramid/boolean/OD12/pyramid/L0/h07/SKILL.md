---
name: OD-od12-h07
description: |
  The example demonstrates that when the customer is a **Member** (fact **b**), the promotion is **\"CNY 20 off\"**, even if other conditions (like store-brand items, app usage, or weekend orders) are not met. This aligns with the second condition: **b OR e** (member or store-brand item) → **\"CNY 20 off\"**.
---

The example demonstrates that when the customer is a **Member** (fact **b**), the promotion is **"CNY 20 off"**, even if other conditions (like store-brand items, app usage, or weekend orders) are not met. This aligns with the second condition: **b OR e** (member or store-brand item) → **"CNY 20 off"**. 

**Skill:**  
If the customer is a **Member** (fact **b**), the promotion is **"CNY 20 off"**, regardless of other factors. This is part of a condition that includes **b OR e** (member or store-brand item).  

**Unresolved Alternative:**  
The promotion could also be triggered by **e** (store-brand item) being true, but in this case, **b** alone suffices. The conditions are structured to prioritize **b** over **e** in this scenario.  

**Instance-Specific Guidance:**  
- Check if **b** (member) is true first. If yes, apply **"CNY 20 off"**.  
- If **b** is false, check **e** (store-brand item) for the same promotion.  
- Other facts (a, c, d, f) are used in separate conditions but do not apply here.  

**Label:**  
"Double points", "CNY 20 off", "Free shipping", or "No promotion" (based on conditions).  
In this case, **"CNY 20 off"** is correct.
