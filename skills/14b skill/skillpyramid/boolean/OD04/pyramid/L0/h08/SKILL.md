---
name: OD-od04-h08
description: |
  **Skill:**
---

**Skill:**  
If the customer is a **Member** (b) **and** the order includes a **store-brand item** (e), then **"Double points"** applies. This is supported by trajectory **H08**, where both facts were true, and the correct label was "Double points".  

**Unresolved Alternatives:**  
- Other combinations of facts (e.g., app usage + subtotal ≥ 200) may map to other promotions, but they are untested in this instance.  
- The default ("No promotion") remains unconfirmed unless all conditions fail.  

**Instance-Specific Guidance:**  
Prioritize checking for **b AND e** first. If true, apply "Double points". Otherwise, evaluate subsequent conditions.
