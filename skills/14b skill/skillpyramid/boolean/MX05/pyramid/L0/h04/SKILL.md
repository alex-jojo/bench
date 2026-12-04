---
name: MX-mx05-h04
description: |
  Skill for Future Cases
---

### Skill for Future Cases
**Observation:**  
- The email explicitly states a deadline (d) and the customer's business is affected (b), with no workaround (c).  
- The sender is an executive (e) but instructs to follow the usual schedule (f is false).  

**Provisional Skill:**  
If an email includes a deadline (d), the customer's business is affected (b), and no workaround exists (c), **but the sender explicitly instructs to follow the usual schedule** (f is false), **do not assign P0**. Instead, evaluate the deadline (d) and executive sender (e) as indicators for **P1**.  

**Unresolved Alternatives:**  
- The exact mapping of conditions to labels (e.g., whether d + e triggers P1) remains untested in this case.  
- The role of the sender (e) in escalating priority (e.g., whether e alone increases priority) is not confirmed.  

**Cited Trajectory ID:** H04  
**Instance-Specific Guidance:**  
- A deadline (d) and executive sender (e) suggest urgency, but the absence of an urgent request (f) and the presence of a workaround (c) or normal service (a) may reduce priority. Use **P1** when d and b are true, and f is false.
