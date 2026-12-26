---
name: OD-od07-h18
description: |
  **Skill:**
---

**Skill:**  
If the customer is a **Member** (b) **AND** the merchandise subtotal is at least CNY 200 (d), apply **"Free shipping"**. This is supported by trajectory H18, where these two facts were true, and the correct promotion was "Free shipping". Other conditions (e.g., involving store-brand items or order channel) are not tested here but may apply in different cases.  

**Unresolved Alternatives:**  
- Could "Free shipping" also apply under other conditions (e.g., store-brand items + weekend orders)?  
- Is "Member" status alone sufficient for another promotion if subtotal < CNY 200?  

**Instance-Specific Guidance:**  
Prioritize checking **b (Member)** and **d (subtotal ≥ 200)** first. If both are true, apply "Free shipping". Otherwise, evaluate remaining conditions.
