---
name: OD-od12-h19
description: |
  The instance has a customer with 2 prior orders (a: false), membership status \"Member\" (b: true), app order (c: true), subtotal 86 CNY (d: false), third-party brands (e: false), and Wednesday order (f: false).
---

The instance has a customer with 2 prior orders (a: false), membership status "Member" (b: true), app order (c: true), subtotal 86 CNY (d: false), third-party brands (e: false), and Wednesday order (f: false). 

**Conditions Evaluation:**
- **Condition 1:** "b and c" (Member and app) → **True** (both facts are true). This would trigger the promotion associated with this condition. 
- **Condition 2:** "d or e" (subtotal ≥200 or store-brand) → False. 
- **Condition 3:** "f" (Saturday/Sunday) → False. 

**Label Inference:** The first true condition is "b and c", which maps to **"Double points"** (as "Free shipping" is not applicable here). The user submitted "Free shipping", which is incorrect because the conditions do not meet the criteria for that label. 

**Skill:**  
If a customer is a "Member" and placed the order via the app, the promotion is **"Double points"**.  
**Unresolved Alternative:** The conditions for "CNY 20 off" or "Free shipping" are not met in this case, but their applicability depends on other untested fact combinations.  

**Instance-Specific Guidance:**  
- "Double points" applies when both membership and app usage are true.  
- "Free shipping" requires either Saturday/Sunday (f) or a higher subtotal (d).  
- "CNY 20 off" might apply if store-brand items (e) were included, but this case does not meet that.
