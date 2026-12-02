---
name: OD-od05-h01
description: |
  The correct promotion applied is **\"Double points\"**.
---

The correct promotion applied is **"Double points"**. 

**Skill Induction:**  
The order is a first order (a = true), which satisfies the first condition, leading to the "Double points" promotion. The submitted "Free shipping" was incorrect, indicating that the first true condition (a) was not considered in the user's analysis. The other conditions (d and e) are also true but were not prioritized due to the first condition being met.  

**Instance-Specific Guidance:**  
- **First order (a = true)** triggers "Double points" as the first valid condition.  
- The presence of a store-brand item (e = true) and subtotal (d = true) does not override the first condition.  
- **Unresolved alternative:** If conditions were ordered differently, "CNY 20 off" or "Free shipping" might apply, but the given facts prioritize "Double points".  

**Markdown Skill:**  
If the customer is a first order (a = true), apply **"Double points"**. Otherwise, check for subtotal ≥ CNY 200 (d) or store-brand item (e) if applicable. Default to "No promotion" if none apply.
