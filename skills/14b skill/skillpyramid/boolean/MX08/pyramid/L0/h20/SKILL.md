---
name: MX-mx08-h20
description: |
  Skill:
---

### Skill:  
**If the email reports a service failure (a), the customer's business is affected (b), and no workaround is available (c), the priority is P0.**  

**Observations from this case:**  
- **a (service failure), b (business blocked), and c (no workaround)** are all explicitly true in the email.  
- **d (deadline)** is also true, but the presence of **a + b + c** alone triggers **P0** under the priority rules.  
- The sender requested "usual schedule" (f = false), so urgency from the sender is not a factor here.  

**Unresolved alternatives:**  
- The exact conditions for P1 and P2 are not fully tested here, as the email’s a + b + c combination overrides them.  
- Whether **d** (deadline) alone would elevate a case to P1 without a + b + c remains untested.  

**Supporting trajectory ID:** H20  

**Instance-specific guidance:**  
Prioritize **P0** when all three of **a, b, c** are true, regardless of deadlines or sender status. This reflects the highest urgency due to critical service failure and blocked business operations.
