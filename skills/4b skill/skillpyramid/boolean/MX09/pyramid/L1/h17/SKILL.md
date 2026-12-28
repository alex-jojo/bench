---
name: MX-mx09-h17
description: |
  **Skill:**
---

**Skill:**  
[reuse skill: email-priority-determination | when: a, d, c, b, e, f are evaluated in sequence | provides: priority P0-P3 based on first true condition]

**Observations:**  
- **d (Deadline):** True (deadline of 09:00 on November 10).  
- **e (Executive):** True (sender is CFO).  
- **f (Urgent action):** True ("This is urgent. Please act immediately...").  

**Analysis:**  
The conditions are evaluated in order. The first true condition is **d (deadline)**, which triggers the priority **P2**. However, the presence of **f (urgent action)** could override this, but since **d** is checked first, it takes precedence. The default (if none of the conditions apply) would be P3.  

**Unresolved Alternatives:**  
- If the deadline is near (e.g., within 24 hours), does it still map to P2?  
- If the sender is an executive but no deadline is specified, does **e** alone trigger P1?  

**Instance-Specific Guidance:**  
- Prioritize **d (deadline)** over **f (urgent action)** when both are true.  
- If **d** is true, use **P2** regardless of **e** or **f**.
