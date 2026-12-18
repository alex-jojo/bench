---
name: MX-mx04-h17
description: |
  **Skill:**
---

**Skill:**  
When an email reports a service failure (a) but the customer's business is unaffected (b), includes a deadline (d), and no workaround (c) is available, but the sender does not explicitly request urgent action (f) or hold an executive role (e), the priority defaults to **P3** unless the conditions (a ∧ f), (b ∧ d), or (c ∧ e) are met. This instance aligns with the default, as none of the three conditions are satisfied, despite the service failure and deadline.  

**Unresolved Alternative:**  
If the deadline (d) and lack of workaround (c) are prioritized over the customer's unaffected status (b), the priority might shift to **P1**, but the current conditions (as per the three ordered checks) rule this out.  

**Guidance:**  
- **P3** is the default when no combination of (a ∧ f), (b ∧ d), or (c ∧ e) is true.  
- Prioritize **P0** if the sender is an executive (e) or explicitly demands urgent action (f), even if other conditions are unmet.  
- **P1** applies if the customer’s business is affected (b) with a deadline (d) or if a workaround is unavailable (c) and the sender is an executive (e).  

**Instance-Specific:**  
In this case, the service failure (a) and deadline (d) are present, but the customer is unaffected (b), no workaround exists (c), and the sender is not an executive (e) or requesting urgency (f). Thus, the default **P3** is applied.
