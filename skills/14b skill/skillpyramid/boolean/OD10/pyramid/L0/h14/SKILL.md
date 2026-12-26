---
name: OD-od10-h14
description: |
  **Provisional Skill for Instance H14:**
---

**Provisional Skill for Instance H14:**

- **Observations:**  
  - The order includes a store-brand item (`e = true`) and has a merchandise subtotal ≥ CNY 200 (`d = true`).  
  - These two facts together satisfy the first evaluated condition, which maps to **"Free shipping"**.  

- **Unresolved Alternatives:**  
  - The user incorrectly assumed "CNY 20 off" applied, likely due to the presence of `a = true` (first order) and `c = true` (app purchase). However, the first condition (combining `d` and `e`) takes precedence.  
  - The exact structure of the three conditions is not fully determined, but `d ∧ e` → "Free shipping" is strongly supported by this case.  

- **Instance-Specific Guidance:**  
  - Prioritize conditions involving `d` (subtotal ≥ 200) and `e` (store-brand item) when evaluating promotions.  
  - Avoid assuming "CNY 20 off" applies unless the first condition explicitly includes `a ∧ c` and no higher-priority condition is met.  

**Skill:**  
If an order includes a store-brand item **and** has a merchandise subtotal of at least CNY 200, apply **"Free shipping"** regardless of other facts. This combination (`d ∧ e`) takes precedence over other conditions.
