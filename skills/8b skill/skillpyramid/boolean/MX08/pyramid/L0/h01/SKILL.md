---
name: MX-mx08-h01
description: |
  **Skill:**
---

**Skill:**  
If the email reports a service failure (a), assign **P0**. If the customer's business is affected (b), assign **P1**. If no workaround is available (c), assign **P2**. Otherwise, default to **P3**.  

**Observations:**  
- **a, b, c** are all false in the example (no service failure, no business impact, workaround exists).  
- **e** (sender is executive) and **f** (urgent request) are not part of the three conditions.  
- The default **P3** is applied because none of the three conditions (a, b, c) are met.  

**Unresolved Alternative:**  
The sender being an executive (e) could influence priority, but the current policy does not explicitly prioritize executive senders unless tied to a condition (e.g., urgency or deadline). This remains untested.  

**Guidance:**  
Prioritize based on **a, b, c** in order. Executive senders (e) or deadlines (d) are not explicitly tied to priority in this case. If future emails include deadlines or urgent requests (d/f), they may require revisiting the conditions.
