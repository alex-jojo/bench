---
name: OD-od03-h11
description: |
  The example demonstrates that when the order is placed on Saturday (fact f is true) and none of the earlier conditions (a, b, c, d, e) are met, the promotion is \"Free shipping\". This aligns with the third condition (e or f) being true, which triggers the \"Free shipping\" promotion.
---

The example demonstrates that when the order is placed on Saturday (fact f is true) and none of the earlier conditions (a, b, c, d, e) are met, the promotion is "Free shipping". This aligns with the third condition (e or f) being true, which triggers the "Free shipping" promotion. 

**Skill:**  
If the order is placed on Saturday or Sunday (fact f is true) and none of the earlier conditions (a, b, c, d, e) are met, the promotion is **"Free shipping"**.  

**Unresolved Alternatives:**  
- If the order includes a store-brand item (e) and is placed on a weekend, the promotion could also be "Free shipping" (since e or f is true).  
- The default "No promotion" applies only when all three conditions (a or b, c or d, e or f) are false.  

**Instance-Specific Guidance:**  
Check the order day (f) first. If it is a weekend and no other conditions are true, apply "Free shipping". Otherwise, default to "No promotion".
