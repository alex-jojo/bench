---
name: MX-mx10-h04
description: |
  **Skill Induction for Instance H04**
---

**Skill Induction for Instance H04**  
**Observations:**  
- **a (service failure)** and **d (deadline)** are both true.  
- **e (executive sender)** is true, but **f (urgent request)** is false.  
- **b (business affected)** and **c (no workaround)** are false.  

**Provisional Skill:**  
> If an email reports a service failure (a) and specifies a deadline (d), regardless of whether the customer's business is affected (b) or a workaround exists (c), prioritize it as **P1**. The presence of an executive sender (e) without an explicit urgent request (f) does not override this.  

**Unresolved Alternatives:**  
- The exact condition structure (e.g., whether (a AND d) alone triggers P1 or P0) remains ambiguous.  
- The role of **e (executive)** in higher-priority conditions (e.g., P0) is untested in this case.  

**Supporting Trajectory ID:** H04  
**Guidance:** Treat (a AND d) as a strong indicator for P1, even without b or c being true. Avoid defaulting to P3 when a deadline is explicitly stated alongside a service failure.
