---
name: OD-od03-h15
description: |
  The example shows that when the merchandise subtotal is at least CNY 200 (d) **and** the order includes a store-brand item (e), the promotion is **\"Free shipping\"**. This aligns with the first condition being evaluated, as the order meets both facts (d and e) and the promotion is applied.
---

The example shows that when the merchandise subtotal is at least CNY 200 (d) **and** the order includes a store-brand item (e), the promotion is **"Free shipping"**. This aligns with the first condition being evaluated, as the order meets both facts (d and e) and the promotion is applied. 

**Skill:**  
If the order has a merchandise subtotal ≥ CNY 200 **and** includes a store-brand item, the promotion is **"Free shipping"**.  

**Unresolved Alternatives:**  
- The first condition might also involve other combinations (e.g., membership status + subtotal), but the example's facts (d and e) are the first to be true.  
- The default "No promotion" applies only if none of the conditions are met.  

**Instance-Specific Guidance:**  
Check for **d and e** first. If true, apply "Free shipping". Otherwise, evaluate other conditions.
