---
name: MX-mx12-h03
description: |
  The email's priority is **P2** due to the sender explicitly requesting urgent action (fact **f**). The three conditions are evaluated in order: **f (urgent request)** is true, overriding other conditions. The customer's business is unaffected (b is false), no workaround is needed (c is false), and the deadline (d) is true but not the first condition met. The sender is not an executive (e is false).
---

The email's priority is **P2** due to the sender explicitly requesting urgent action (fact **f**). The three conditions are evaluated in order: **f (urgent request)** is true, overriding other conditions. The customer's business is unaffected (b is false), no workaround is needed (c is false), and the deadline (d) is true but not the first condition met. The sender is not an executive (e is false). 

**Skill:**  
If the sender explicitly asks for urgent action (f), prioritize **P2**. If not, check deadlines (d) for **P1**. If neither, evaluate service failures (a) for **P0** or defaults (P3).  
**Unresolved alternative:** The deadline (d) could also trigger **P1**, but the urgent request (f) takes precedence.  
**Instance-specific guidance:** Always prioritize **f** over deadlines (d) when both are present.
