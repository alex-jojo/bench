---
name: MX-mx04-h13
description: |
  **Skill:**
---

**Skill:**  
If the email reports a service failure (a), indicates the customer's business is affected (b), or states no workaround is available (c), prioritize **P0**. If the email mentions a deadline (d) or the sender is an executive (e), prioritize **P1**. If the sender explicitly requests urgent action (f), prioritize **P2**. Default to **P3** if none apply.  

**Observations for H13:**  
- **Condition 1 (a OR b OR c)** is true due to "no workaround available" (c).  
- **Condition 3 (f)** is also true ("urgent" request), but it is overridden by Condition 1.  
- **Unresolved Alternative:** The email’s urgency (f) could independently justify P2, but the presence of c (no workaround) elevates priority to P0.  

**Guidance:**  
Prioritize **P0** when **c** is true, even if **f** is also present. Ensure **a**, **b**, or **c** are evaluated first to avoid overruling higher-priority conditions.
