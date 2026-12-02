---
name: MX-mx10-h10
description: |
  The email reports a service failure (a = true) and includes a deadline (d = true). The sender is an executive (e = true) and explicitly requests urgent action (f = true). However, the customer's business is unaffected (b = false), and a workaround is available (c = false).
---

The email reports a service failure (a = true) and includes a deadline (d = true). The sender is an executive (e = true) and explicitly requests urgent action (f = true). However, the customer's business is unaffected (b = false), and a workaround is available (c = false). 

**Skill Induction:**  
The conditions prioritize service failure (a) and deadlines (d) as the most critical factors. The sender's executive role (e) and explicit urgency (f) also elevate priority, but these are secondary to a service failure. The default (d) is overridden by the service failure.  

**Conclusion:**  
The correct priority is **P0** (service failure and deadline). The submitted label (P3) was incorrect.  

**Skill:**  
If an email reports a service failure (a) and includes a deadline (d), prioritize as **P0**. Executive involvement (e) or explicit urgency (f) do not override this unless a is false. Unresolved: If a service failure occurs without a deadline, prioritize based on e/f.  

**Instance-Specific Guidance:**  
- **P0** applies when a service failure is confirmed and a deadline exists.  
- **P3** is only valid if no service failure, no deadline, and no executive/urgent request.
