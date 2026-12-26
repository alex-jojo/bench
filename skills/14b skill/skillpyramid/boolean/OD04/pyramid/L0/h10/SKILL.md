---
name: OD-od04-h10
description: |
  **Skill:**
---

**Skill:**  
When a customer is a **Member** (b) and placed the order via the **App** (c), this combination triggers a promotion (e.g., "Double points" or "CNY 20 off"). Even if other facts (e.g., store-brand item or weekend order) are true, the first applicable condition takes precedence. The default "No promotion" is only valid if **none** of the three conditions are met.  

**Observations from H10:**  
- **b (Member)** and **c (App)** are true → Likely triggers a promotion (e.g., "Double points").  
- **e (store-brand)** and **f (Saturday)** are also true, but the first condition (b AND c) would override.  

**Unresolved Alternatives:**  
- The exact mapping of conditions to labels (e.g., which condition corresponds to "Double points") is unclear.  
- It’s possible that "Free shipping" or "CNY 20 off" applies if the conditions involve **e AND f** or **d (subtotal ≥ 200)**, but **d is false** here.  

**Guidance:**  
Prioritize checking **b AND c** first, as they are true in this case. Avoid defaulting to "No promotion" unless all three conditions are explicitly false.
