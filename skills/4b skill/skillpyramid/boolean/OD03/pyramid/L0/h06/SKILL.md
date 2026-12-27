---
name: OD-od03-h06
description: |
  The example demonstrates that when the order is placed on Saturday or Sunday (fact f), the promotion is **\"Free shipping\"**. This occurs because the first condition (e OR f) is met, triggering the promotion.
---

The example demonstrates that when the order is placed on Saturday or Sunday (fact f), the promotion is **"Free shipping"**. This occurs because the first condition (e OR f) is met, triggering the promotion. 

**Skill:**  
If the order is placed on Saturday or Sunday (fact f) **or** includes a store-brand item (fact e), the promotion is **"Free shipping"**. 

**Unresolved Alternative:**  
The first condition (e OR f) could also be triggered by a store-brand item (e) even if the order is not on weekends, leading to "Free shipping". However, the example only confirms the case where f is true. 

**Instance-Specific Guidance:**  
Check fact f (Saturday/Sunday) first. If true, apply "Free shipping". If f is false, check fact e (store-brand item) for the same promotion. If neither is true, proceed to subsequent conditions. 

**Label:** "Free shipping" (confirmed correct in this case).
