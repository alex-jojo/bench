---
name: MX-mx04-h03
description: |
  The email meets condition **b** (\"The customer's business is affected\") and **f** (\"The sender explicitly asks for urgent or immediate action\"). Since **b** is evaluated first and is true, the priority is **P1**.
---

The email meets condition **b** ("The customer's business is affected") and **f** ("The sender explicitly asks for urgent or immediate action"). Since **b** is evaluated first and is true, the priority is **P1**. 

**Skill:**  
If the customer's business is blocked (b = true) and the sender requests urgent action (f = true), prioritize **P1**. However, if **b** is false but **f** is true, the priority depends on the deadline (d) or other factors. Unresolved: Whether **d** (deadline) overrides **b** in ambiguous cases.  

**Instance-specific guidance:**  
- **b** (customer's business affected) takes precedence over **f** (urgent request) when both are true.  
- **f** alone (e.g., "act immediately") is sufficient for **P1**, even without a deadline.  
- **d** (deadline) is not the sole determinant but may influence the priority if **b** is false.
