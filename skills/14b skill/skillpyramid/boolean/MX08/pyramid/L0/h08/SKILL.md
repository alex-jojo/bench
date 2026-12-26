---
name: MX-mx08-h08
description: |
  Skill Induction
---

### Skill Induction

**Observation:**  
The email reports a service failure (a = true) and a deadline (d = true), but the customer's business is unaffected (b = false), and no urgent action is requested (f = false). The sender is not an executive (e = false), and no workaround exists (c = true).  

**Provisional Skill:**  
If **a (service failure)** and **d (deadline)** are present **but b (customer affected) is false**, then the priority is **P2** unless **e (executive sender)** or **f (urgent request)** is true. This avoids over-prioritizing issues that do not directly impact the customer.  

**Unresolved Alternatives:**  
- Could **d (deadline)** alone justify a higher priority (e.g., P1) regardless of customer impact?  
- Might **c (no workaround)** increase urgency even if the customer is unaffected?  

**Supporting Trajectory ID:** H08  

**Instance-Specific Guidance:**  
Prioritize based on **customer impact (b)** and **urgent requests (f)**. A service failure (a) with a deadline (d) but no customer impact (b = false) should be **P2** unless an executive (e) or urgent action (f) is explicitly requested.
