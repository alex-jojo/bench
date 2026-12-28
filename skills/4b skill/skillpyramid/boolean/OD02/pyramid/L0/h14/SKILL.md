---
name: OD-od02-h14
description: |
  **Skill:** If the order has a merchandise subtotal of at least CNY 200 (d) **and** includes a store-brand item (e), the promotion is **\"Double points\"**.
---

**Skill:** If the order has a merchandise subtotal of at least CNY 200 (d) **and** includes a store-brand item (e), the promotion is **"Double points"**.  

**Observations:**  
- The order met **d** (subtotal ≥ CNY 200) and **e** (store-brand item), triggering the first condition.  
- **f** (Saturday) and **c** (app) were false, so they were not evaluated.  

**Unresolved Alternatives:**  
- Could there be a scenario where **f** (Saturday) alone triggers a different promotion? (e.g., "CNY 20 off")  
- Is there a possibility that **d** and **f** could both apply, but the first condition takes precedence?  

**Instance-Specific Guidance:**  
- Always check **d** and **e** first, as they directly lead to "Double points" in this case.  
- If **d** and **e** are false, evaluate **f** (Saturday) next.
