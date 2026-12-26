---
name: MX-mx09-h08
description: |
  **Skill:**
---

**Skill:**  
When an email contains a deadline (d) and no higher-priority conditions (a+b+c or a+b) are met, prioritize as **P2**.  

**Observations:**  
- The email includes a deadline (d: "delivery must be completed by 09:00 on November 10").  
- **a (service failure)** is false (service is "running normally").  
- **b (business affected)** is true (customer work is blocked).  
- **c (no workaround)** is true.  
- However, **a is false**, so the first two conditions (a+b+c and a+b) are not triggered.  
- The deadline (d) triggers **P2**.  

**Unresolved Alternatives:**  
- The sender is an executive (e), but this fact does not override the deadline-based priority (d).  
- The request to "follow the usual schedule" negates **f** (urgent action request), but **d** still applies.  

**Instance-Specific Guidance:**  
- **P2** is correct when a deadline is explicitly stated, even if business is affected and no workaround exists, **but** service failure (a) is not present.  
- **P0** requires **all three** of a, b, and c to be true.  

**Cited Trajectory:** H08.
