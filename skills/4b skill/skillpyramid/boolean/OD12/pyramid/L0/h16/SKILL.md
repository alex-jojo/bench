---
name: OD-od12-h16
description: |
  **Skill:**
---

**Skill:**  
If the merchandise subtotal is at least CNY 200, the promotion is **"CNY 20 off"**. This condition is checked first, overriding other potential promotions like membership discounts or weekend offers.  

**Observations:**  
- The order met **d (merchandise subtotal ≥ 200)**, which triggered **"CNY 20 off"**.  
- **f (Saturday)** and **b (Member)** were also true but were not evaluated because **d** was the first valid condition.  

**Unresolved Alternatives:**  
- The promotion could depend on **f (weekend)** if **d** were false.  
- **b (Member)** might lead to "Double points" if **d** were not met, but this case confirms **d** takes precedence.  

**Instance-Specific Guidance:**  
Check **d (merchandise subtotal)** first. If true, apply **"CNY 20 off"**. Otherwise, evaluate other conditions in order.
