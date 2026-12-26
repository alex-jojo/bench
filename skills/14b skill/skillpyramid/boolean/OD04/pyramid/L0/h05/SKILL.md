---
name: OD-od04-h05
description: |
  **Skill:**
---

**Skill:**  
If the order includes a store-brand item (e) and the subtotal is ≥ CNY 200 (d), but the order was placed on a weekend (f), the promotion **does not** apply because the third condition (d AND e AND NOT f) fails. This overrides potential triggers from other conditions.  

**Observations from H05:**  
- e (store-brand item) and d (subtotal ≥ 200) are true, but f (weekend) is also true.  
- The third condition (d AND e AND NOT f) is explicitly false due to f being true.  
- Since all three conditions are false, the default "No promotion" is applied.  

**Unresolved Alternatives:**  
- No evidence confirms whether other combinations of conditions (e.g., c AND d) would trigger promotions in different contexts.  
- The exact mapping of the three conditions to labels remains ambiguous without additional examples.  

**Instance-Specific Guidance:**  
When f (weekend) is true, even if d and e are true, the third condition fails, leading to "No promotion" unless another condition (e.g., c AND b) is true.
