---
name: MX-mx01-h11
description: |
  - The email reports a service failure (a = true), but the customer's business is unaffected (b = false), a workaround is available (c = false), and a deadline is stated (d = true). The sender is an executive (e = true) and explicitly requests urgent action (f = true).
---

- The email reports a service failure (a = true), but the customer's business is unaffected (b = false), a workaround is available (c = false), and a deadline is stated (d = true). The sender is an executive (e = true) and explicitly requests urgent action (f = true).  
- Condition 1 (a AND NOT d) is false (a = true, d = true).  
- Condition 2 (e OR f) is true (e = true, f = true), mapping to **P1**.  
- Condition 3 (b AND c) is false (b = false, c = false).  

**Skill**: If a service failure (a) is reported but a deadline (d) is also stated, and the sender is an executive (e) or explicitly requests urgent action (f), prioritize **P1**. This overrides service failures if urgent deadlines or executive involvement are present.  
**Unresolved**: The example confirms P1 for a service failure with a deadline and urgent request, but no explicit rule prevents a service failure from being P0 if no deadline or urgency is present.
