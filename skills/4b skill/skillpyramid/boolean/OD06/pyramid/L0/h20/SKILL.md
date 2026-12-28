---
name: OD-od06-h20
description: |
  **Skill:**
---

**Skill:**  
If the order is placed through the app (**c**) and includes a store-brand item (**e**), the promotion is **"Free shipping"**.  

**Evidence:**  
- In the example, **c** (app) and **e** (store-brand item) are true, leading to "Free shipping" as the correct promotion.  
- The three conditions and default map to the four labels, with the first true condition (c AND e) determining the result.  

**Unresolved Alternatives:**  
- Other conditions (e.g., **d** and **f** for "CNY 20 off" or **a**/**b** for "Double points") may apply in different scenarios, but the example confirms the priority of **c AND e**.  
- The default ("No promotion") is only used if none of the three conditions are met.  

**Instance-Specific Guidance:**  
- Check **c** and **e** first. If both are true, apply "Free shipping".  
- If **c** or **e** is false, evaluate other conditions (e.g., **d** and **f**, or **a**/**b**).  
- If all conditions fail, default to "No promotion".
