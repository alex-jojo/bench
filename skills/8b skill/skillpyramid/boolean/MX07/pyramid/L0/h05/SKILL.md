---
name: MX-mx07-h05
description: |
  **Skill:**
---

**Skill:**  
When the email indicates the customer's business is affected (b = true), the priority is P1, regardless of other conditions like a deadline (d) or no workaround (c). The presence of a deadline (d) does not override this priority if b is already true. The sender's role (e) and explicit urgency (f) are not applicable in this case.  

**Supporting Observations:**  
- **Trajectory H05:** The email explicitly states the customer's work is blocked (b = true), leading to P1. Despite the deadline (d = true) and no workaround (c = true), the priority is determined by b.  
- **Unresolved Alternative:** If multiple conditions (e.g., b and d) are true, the order of evaluation (a → b → c) ensures b takes precedence, but this could vary if the policy prioritized deadlines differently.  

**Guidance:**  
Prioritize P1 when the customer's business is blocked (b = true), even if other factors like deadlines (d) or lack of workarounds (c) are present. Always evaluate conditions in the specified order (a → b → c) to avoid overriding critical business impact.
