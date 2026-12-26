---
name: OD-od12-h04
description: |
  **Provisional Skill:**
---

```markdown
**Provisional Skill:**  
If the customer's first order (a) **AND** merchandise subtotal ≥ CNY 200 (d), apply **"CNY 20 off"**.  

**Supporting Evidence:**  
- Trajectory H04 confirms this rule:  
  - `prior_completed_orders = 0` (a = true)  
  - `merchandise_subtotal_cny_before_discounts_excluding_shipping = 218` (d = true)  
  - Label "CNY 20 off" was correct.  

**Unresolved Alternatives:**  
- Could other combinations (e.g., a + b + d) also trigger "CNY 20 off"? Not ruled out.  
- The role of membership status (b) in other conditions remains untested.  

**Instance-Specific Guidance:**  
Prioritize checking conditions involving (a) and (d) first for "CNY 20 off."  
```
