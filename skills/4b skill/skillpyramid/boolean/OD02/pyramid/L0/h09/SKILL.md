---
name: OD-od02-h09
description: |
  **Skill:**
---

**Skill:**  
If the customer placed the order through the app (c) **and** the merchandise subtotal is at least CNY 200 (d), then the promotion is **"Double points"**.  

**Observations:**  
- In the example, **c** (app) and **d** (subtotal ≥ 200) are both true, satisfying the first condition.  
- The promotion "Double points" was correctly applied, confirming this rule.  

**Unresolved Alternatives:**  
- The second condition (e and f) could also apply if the order included a store-brand item (e) and was placed on a weekend (f). However, in this case, **f** is false (Wednesday), so it was not triggered.  
- The third condition (a and b) would apply if the customer was a first-time order (a) and a member (b), but both are false here.  

**Instance-Specific Guidance:**  
- Check **c** and **d** first. If both are true, apply "Double points".  
- If not, evaluate **e** and **f** next.  
- If neither, default to "No promotion".  

**Note:** This rule is based on a single example and may not account for edge cases where conditions overlap. Further data is needed to confirm consistency.
