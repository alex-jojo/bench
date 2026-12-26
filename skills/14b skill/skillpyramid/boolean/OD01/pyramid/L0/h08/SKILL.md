---
name: OD-od01-h08
description: |
  **Skill:**
---

**Skill:**  
If the customer is a "Member" **AND** the order includes a store-brand item, apply **"Double points"**.  

**Observations from H08:**  
- **b (Member)** and **e (store-brand item)** are both true, triggering "Double points" as the first valid condition.  
- Other facts (a, c, d) are false, and **f (Saturday)** is unused in this case.  
- The default ("No promotion") is not applied because the first condition is satisfied.  

**Unresolved Alternatives:**  
- The role of **f (weekend order)** and **d (subtotal ≥ 200)** in other conditions remains untested here.  
- The exact grouping of facts into conditions is inferred but not explicitly confirmed by this case alone.  

**Instance-Specific Guidance:**  
Prioritize checking for **b AND e** first. If true, apply "Double points" regardless of other facts.
