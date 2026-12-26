---
name: OD-od07-h02
description: |
  **Skill:**
---

**Skill:**  
When the merchandise subtotal is ≥ CNY 200 (fact **d**), the promotion applied is **"Free shipping"**. This overrides the default "No promotion" even if other facts (e.g., order channel, membership) are false.  

**Observations from H02:**  
- Fact **d** is true (subtotal = CNY 218).  
- All other facts (**a, b, c, e, f**) are false.  
- The correct label is **"Free shipping"**, not "No promotion" (as submitted).  

**Unresolved Alternatives:**  
- The specific condition(s) mapping to "Free shipping" are not fully specified in the task definition.  
- Other promotions (e.g., "Double points," "CNY 20 off") may require additional facts not present here.  

**Instance-Specific Guidance:**  
Prioritize fact **d** (subtotal ≥ CNY 200) as a standalone trigger for **"Free shipping"**. If no other conditions are met, default to "No promotion" only if **d** is false.
