---
name: OD-od05-h12
description: |
  **Skill:**
---

**Skill:**  
If the customer is a first order (a is true), the promotion is **"Double points"**.  

**Observations:**  
- The order meets **a (first order)**, triggering the promotion.  
- Other facts (b: member, c: app, e: store-brand) are not used in this case because the first condition is true.  
- The default ("No promotion") is not applied.  

**Untested Possibility:**  
If the first condition (a) is false, the promotion could depend on other conditions (e.g., b and c, or e and d). However, this example does not test those scenarios.  

**Instance-Specific Guidance:**  
- Always check **a (first order)** first. If true, apply **"Double points"**.  
- If a is false, evaluate **b and c** (member + app) for **"CNY 20 off"**, then **d or e** (subtotal ≥200 or store-brand) for **"Free shipping"**, else **"No promotion"**.  

**Unresolved Alternative:**  
The third condition (d or e) could involve **f (order day)**, but this case does not test it.
