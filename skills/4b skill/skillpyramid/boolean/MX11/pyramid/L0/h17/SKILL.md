---
name: MX-mx11-h17
description: |
  **Skill:**
---

**Skill:**  
The priority is **P0** if the email reports a service failure (a), the customer's business is affected (b), there is a stated deadline (d), the sender is an executive (e), or the sender explicitly asks for urgent/immediate action (f). If no workaround is available (c), the priority is **P1**. If none of these conditions are met, the priority defaults to **P3**.  

**Explanation:**  
- **P0** is triggered by any of the high-urgency factors: service failure (a), customer impact (b), deadline (d), executive sender (e), or explicit urgent request (f).  
- **P1** is triggered by the absence of a workaround (c).  
- **P3** is the default if none of the above apply.  

**Unresolved Alternatives:**  
- The email could also involve multiple conditions (e.g., both a and f are true), but the priority is determined by the **first true condition** in the ordered hierarchy.  
- The presence of a deadline (d) or urgent request (f) overrides lower-priority conditions (e.g., c) in this case.  

**Instance-Specific Guidance:**  
- **Check for urgency** (f) or deadlines (d) first, as they directly map to P0.  
- **No workaround (c)** is a strong indicator for P1 but is overridden by P0 if other conditions are met.
